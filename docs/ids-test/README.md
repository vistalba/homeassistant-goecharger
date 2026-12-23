# Test: PV-Daten an den Charger senden (`ids`)

Ziel: klären, ob der Charger `ids` von aussen annimmt, wie er es zurückmeldet und was passiert, wenn keine Daten mehr kommen. Erst danach wird `ids` in der Integration gebaut.

`<IP>` = IP-Adresse deines Chargers. Alle Werte sind erfunden (Testwerte), nichts davon wird dauerhaft gespeichert.

## Vorbereitung

- **Kein Auto angesteckt** (sonst kann der Charger mit den erfundenen Werten zu laden beginnen).
- **EVCC pausieren** (Ladepunkt auf «Aus»), damit EVCC während des Tests nichts schreibt.
- Browser oder Terminal im selben Netz wie der Charger.

## Schritt 0: Einstellungen sichern

`goe_settings.py` (in diesem Ordner, nur Python 3, keine Pakete) in einen Ordner kopieren und dort:

```bash
python3 goe_settings.py backup <IP>
```

Speichert Lademodus, Eco-/PV-Einstellungen, Daily Trip, Force-State, Strom und Phasenmodus in `goe-backup.json` (ohne Seriennummer, IP, WLAN). `ids` selbst ist keine Einstellung: Der Charger speichert es nicht dauerhaft.

## Schritt 1: Ausgangslage lesen

```
http://<IP>/api/status?filter=ids,pgrid,ppv,pakku,inva,lpsc,dsrc,ido,fup,lmo,fst,pgt,frm,fzf
```

Antwort kopieren (enthält keine persönlichen Daten).

## Schritt 2: Einmal senden

Browser:

```
http://<IP>/api/set?ids={"pGrid":-1500,"pPv":2500,"pAkku":0}
```

Falls der Browser das nicht annimmt, dieselbe URL kodiert:

```
http://<IP>/api/set?ids=%7B%22pGrid%22%3A-1500%2C%22pPv%22%3A2500%2C%22pAkku%22%3A0%7D
```

Terminal (macOS/Linux):

```bash
curl -g 'http://<IP>/api/set?ids={"pGrid":-1500,"pPv":2500,"pAkku":0}'
```

Erwartet: `{"ids":true}`. Eine Fehlermeldung als Text genau kopieren.

## Schritt 3: Sofort zurücklesen (innerhalb 10 Sekunden)

```
http://<IP>/api/status?filter=ids,pgrid,ppv,pakku,inva,lpsc,dsrc
```

Erwartet: `pgrid` -1500, `ppv` 2500, `pakku` 0, `inva` klein (Alter der Daten in ms).

## Schritt 4: Nicht mehr senden, warten

Dieselbe URL wie in Schritt 3 nach etwa **30 Sekunden**, **2 Minuten** und **5 Minuten** nochmals öffnen.

Interessant: Werden `pgrid`/`ppv` irgendwann `null`? Wie gross wird `inva`? Ändert sich `dsrc`?

## Schritt 5: Andere Vorzeichen

Wie Schritt 2 und 3, aber mit Netzbezug und ohne Batterie und PV:

```
http://<IP>/api/set?ids={"pGrid":800}
```

Zurücklesen: Ist `ppv` und `pakku` jetzt `null` oder noch der alte Wert?

## Schritt 6 (optional, mit Auto): Regelt der Charger?

Nur wenn Schritte 2 bis 5 funktionieren. Auto anstecken, in der go-e-App Eco mit PV-Überschuss einschalten (Startleistung z. B. 1400 W), dann während 2 Minuten alle 5 Sekunden senden:

```bash
for i in $(seq 24); do curl -s -g 'http://<IP>/api/set?ids={"pGrid":-3000,"pPv":4000}'; echo; sleep 5; done
```

Beobachten: Beginnt der Charger zu laden? Was zeigt die go-e-App? Danach Schleife beenden und beobachten, wann er wieder stoppt.

## Am Ende

```bash
python3 goe_settings.py compare <IP>   # zeigt, was sich geändert hat
python3 goe_settings.py restore <IP>   # schreibt nur Geändertes zurück und prüft
```

Erwartet: «Restored: same as the backup.» Danach EVCC wieder einschalten.

- Mir die Antworten aus Schritt 1, 3, 4 und 5 schicken (und die Beobachtungen aus Schritt 6). Seriennummer, IP oder WLAN-Namen bitte nicht mitschicken; die Filter oben enthalten sie nicht.
