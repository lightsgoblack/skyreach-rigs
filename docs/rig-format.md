# The rig file

A rig is a `.skyrig` file: plain JSON that describes one set of equipment and how Skyreach should run it.

```json
{
  "skyreachRig": 1,
  "code": "heq5-80ed-183mc",
  "title": "HEQ5 Pro, Evostar 80ED, ASI183MC Pro",
  "author": "Night Owl",
  "tested": true,
  "updated": "2026-11-28",
  "tags": ["color", "refractor"],
  "telescope": { "name": "Sky-Watcher Evostar 80ED", "apertureMM": 80, "focalLengthMM": 600 },
  "focalMultiplier": 0.85,
  "camera": { "name": "ZWO ASI183MC Pro", "sensorWidthMM": 13.2, "sensorHeightMM": 8.8, "pixelSizeMicrons": 2.4 },
  "mount": { "name": "Sky-Watcher HEQ5 Pro", "kind": "equatorial", "goTo": true },
  "devices": [
    { "kind": "telescope", "transport": "indi", "name": "EQMod Mount", "match": "eqmod" },
    { "kind": "camera", "transport": "indi", "name": "ZWO CCD ASI183MC Pro", "match": "183mc" }
  ],
  "exposure": { "binning": 1, "gain": 111, "offset": 10 },
  "plans": [ { "seconds": 120, "count": 60 } ],
  "options": { "minimumAltitude": 30, "coolerTargetC": -10, "autofocusAtStart": false }
}
```

Only `skyreachRig`, `code` and `title` are required. Notes on the rest:

- `code`: 4 to 24 letters and digits. Case, spaces and dashes are ignored, so `heq5-80ed-183mc` is `HEQ580ED183MC`.
- `tested`: true only when the author ran this on the real equipment. The app shows which rigs are untested.
- `telescope`: aperture and focal length in mm. Use 0 for unknown and the app asks before plate solving.
- `mount.kind`: `equatorial`, `altAz` or `starTracker`.
- `devices`: `kind` is `telescope`, `camera`, `focuser` or `filterWheel`. `transport` is `alpaca`, `indi`,
  `nexstar`, `lx200`, `synscan`, `theskyx`, `usb` or `plugin`. `match` is lowercase text found in the name the
  server shows for the device, which is how the app picks it from the list. No host: that is the person's own
  network. A `plugin` device names its definition in `plugin` (see [device-add-ons.md](device-add-ons.md)), and the rig can carry
  that definition in `plugins`.
- `filters`: names in wheel slot order. `guider`: `phd2` or `builtIn`.
- `plans`: what a new target starts with. A plan may set its own `binning`, `gain` and `offset`.
- `options`: sequence settings such as `minimumAltitude`, `coolerTargetC`, `autofocusAtStart`, `autofocusEveryMinutes` and `ditherEveryFrames`. Keys left out keep the app's defaults, and `null` switches an
  optional one off.

## What a shared rig can never do

Every rig is checked before use, wherever it came from:

- Numbers are held to safe ranges: exposure 0.001 to 3600 s, minimum altitude 0 to 85 degrees,
  cooler -50 to 30 C, and so on. Out-of-range values move to the nearest safe one and the app says so.
- Text is cut to length and cleaned of control characters. A document over 64 KB is refused.
- Devices, guiders and mount kinds this build does not know are dropped, not guessed.
- Dates (`stopAt`) are removed. A rig holds no hosts, passwords, places or account details by design.
- The mount's own safety (horizon limit, Sun avoidance, confirm before motion) is not part of a rig and cannot
  be changed by one.

Before a rig is published, `privacyFindings()` looks for text shaped like an IP address, an email, a web link,
coordinates, a MAC address or a password, and the app blocks sharing until it is edited.
