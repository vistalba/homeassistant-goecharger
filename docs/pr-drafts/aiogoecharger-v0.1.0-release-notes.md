# Release Notes aiogoecharger v0.1.0

In GitHub: Releases → v0.1.0 → Edit → Text unten einfügen → Update release.

---

First release: an asynchronous Python client for the local HTTP API v1 and v2 of the go-eCharger wallbox.

## Highlights

- **asyncio and aiohttp.** You can pass in the session of your application, e.g. the one Home Assistant uses.
- **API v1 and API v2.**
  - API v1: `/status` and `/mqtt?payload=`.
  - API v2: `/api/status` and `/api/set`.
  - The version is detected automatically, or you set it.
- **One data model for both APIs** (`ChargerStatus`).
  - SI units: V, A, W, kWh, °C.
  - Enums for car state, errors, access control, cable lock, stop mode, phase mode and force state.
- **Settings are checked.**
  - Values are validated before they are sent.
  - The answer of the charger is checked: if the charger keeps the old value, you get `GoeChargerSetError`.
- **Clear errors:** `GoeChargerConnectionError`, `GoeChargerResponseError`, `GoeChargerSetError` and `GoeChargerNotSupportedError`, all subclasses of `GoeChargerError`.
- **Fully typed** (`py.typed`, mypy strict). Dependencies: aiohttp and yarl only.

## API v2

- Temperatures also with firmware 60.x, which sends none via API v1.
- A temperature sensor that sends `null` stays `None`; the others keep their values.
- Model and variant (11 kW / 22 kW), friendly name, phase mode (1 or 3 phases) and force state.
- API v2 has no stop mode: the charger stops by kWh as soon as a charge limit is set. `StopMode.MANUAL` removes the charge limit.

## Tested

- With recordings of a real charger (hardware v4, firmware 60.6), taken via API v1 and v2 at the same moment, both connected and charging. Both APIs give the same values; this also confirmed the units of API v2.
- A parity test with [`goecharger`](https://github.com/cathiele/goecharger) 0.0.16 sends byte-identical requests and reads equal values for every recorded answer.
- 395 tests with 100 % coverage, on Python 3.13 and 3.14 and the lowest and newest supported aiohttp.

## Migration from `goecharger`

The README has a table that maps every `goecharger` method to its `aiogoecharger` equivalent, and lists the intended differences:
- Values are checked instead of clamped.
- The charge limit is rounded.
- LED auto off uses `lse`.
- An unreachable charger raises an error instead of returning zeros.

## Requirements

Python 3.13 or newer, aiohttp 3.10 or newer, yarl 1.9 or newer.

**Full changelog:** https://github.com/vistalba/aiogoecharger/commits/v0.1.0
