# Skyreach rigs

The community list of rig codes and device add-ons for [Skyreach](https://colinrobinson.com/skyreach), the astronomy and astrophotography app for iPhone, iPad and Mac.

A **rig code** presets a whole set of equipment in one step: telescope, camera, mount, focuser, filter wheel, filters, guiding and a starting exposure plan. Find a rig like yours, load it, and adjust from there.

A **device add-on** teaches Skyreach to talk to a focuser or filter wheel it does not know yet, with one small JSON file and no code.

## Use a rig

In Skyreach: Telescope, Rig code, Rig library. The app downloads `index.json` from this repository at most once a day. It is a plain download of one public file: nothing about you or your equipment is sent.

Every rig is checked again on your device before it is used. A rig only changes settings. It can never move a mount, and it cannot change the mount's safety limits.

## Share your rig

1. In Skyreach, set up your equipment, open Rig library and choose Share my rig to save it.
2. Open your rig in the library and choose Send to the community library. A filled-in issue opens here. Read it, then press Submit.
3. A maintainer reviews it and adds it to `rigs/`.

Or open a pull request that adds one file to `rigs/` (or `devices/` for an add-on).

### Before you submit

- **No personal details.** No real names you would not want public, no locations, addresses, IP addresses, emails or passwords. The app blocks the common ones, and reviewers check again.
- **Say whether it is tested.** Set `"tested": true` only if you ran this exact equipment with this rig. Untested rigs are welcome and are marked as such in the app.
- **One rig per file**, named after its code, for example `rigs/heq5-80ed-183mc.skyrig`. Codes are 4 to 24 letters and digits and must be unique.
- **Describe the equipment, not the night.** Leave out targets, dates and site details.

## Formats

- [The rig file](docs/rig-format.md)
- [Device add-ons](docs/device-add-ons.md)

## How the list is built

`scripts/build_index.py` reads every `.skyrig` and `.skydevice` file and writes `index.json`. It runs on every pull request as a check and again after a merge. Run it yourself with `python3 scripts/build_index.py . --out index.json`.

## License

Rigs and device add-ons in this repository are dedicated to the public domain under [CC0 1.0](LICENSE). By submitting one you agree to that. They are settings shared by other observers, offered as is: check them against your own equipment before a night depends on them.
