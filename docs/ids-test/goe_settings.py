#!/usr/bin/env python3
"""Save and restore the settings of a go-eCharger (API v2) around a test.

Only standard Python 3, no packages needed.

    python3 goe_settings.py backup  <IP>    # save the settings to goe-backup.json
    python3 goe_settings.py compare <IP>    # show what differs from the backup
    python3 goe_settings.py restore <IP>    # write back only what differs, then check

Only the settings below are saved and restored. The backup file contains
no serial number, IP address or Wi-Fi name.
"""

import json
import sys
import time
import urllib.parse
import urllib.request

# Settings (read and write) that the ids test or the go-e app can change
KEYS = [
    "lmo",  # charging mode: 3 default, 4 eco, 5 Daily Trip
    "fup",  # eco: use PV surplus
    "fst",  # eco: PV surplus to start charging (W)
    "awp",  # eco: highest price (ct/kWh)
    "pgt",  # PV surplus: grid target (W)
    "fzf",  # PV surplus: zero feed-in
    "fmt",  # PV surplus: minimum charging time (ms)
    "ate",  # Daily Trip: energy (Wh)
    "att",  # Daily Trip: departure (seconds since midnight)
    "frc",  # force state: 0 neutral, 1 off, 2 on
    "amp",  # current (A)
    "psm",  # phase switching: 0 auto, 1 one phase, 2 three phases
]
FILE = "goe-backup.json"


def get(ip: str, path: str) -> dict:
    with urllib.request.urlopen(f"http://{ip}{path}", timeout=10) as response:
        return json.load(response)


def read(ip: str) -> dict:
    status = get(ip, "/api/status?filter=" + ",".join(KEYS))
    # Keys the firmware does not know are missing: they are skipped
    return {key: status[key] for key in KEYS if key in status}


def differences(saved: dict, now: dict) -> dict:
    return {key: value for key, value in saved.items() if now.get(key) != value}


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] not in ("backup", "compare", "restore"):
        print(__doc__)
        return 2
    command, ip = sys.argv[1], sys.argv[2]

    if command == "backup":
        settings = read(ip)
        with open(FILE, "w") as file:
            json.dump(settings, file, indent=2)
        print(f"Saved to {FILE}:")
        print(json.dumps(settings, indent=2))
        return 0

    with open(FILE) as file:
        saved = json.load(file)
    now = read(ip)
    changed = differences(saved, now)
    if not changed:
        print("Same as the backup.")
        return 0
    for key, value in changed.items():
        print(f"{key}: now {json.dumps(now.get(key))}, backup {json.dumps(value)}")
    if command == "compare":
        return 1

    # restore: one setting per request, so an error names the setting
    for key, value in changed.items():
        query = urllib.parse.urlencode({key: json.dumps(value)}, quote_via=urllib.parse.quote)
        print(f"Write {key}={json.dumps(value)}: {get(ip, '/api/set?' + query).get(key)}")
    time.sleep(2)
    left = differences(saved, read(ip))
    if left:
        print("Still different:", ", ".join(left))
        return 1
    print("Restored: same as the backup.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
