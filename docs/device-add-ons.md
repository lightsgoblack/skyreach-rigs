# Device add-ons

An add-on is a `.skydevice` file: JSON that lists what to send for each action and how to read each reply. It is data, never code, so it is safe to pass around and is checked before use. It covers focusers and filter wheels with a simple text command protocol, over a serial port (Mac) or the network (iPhone, iPad and Mac).

Mounts and cameras cannot be add-ons, on purpose. A mount can point at the Sun or drive into its pier, so it gets a reviewed driver with safety limits in front of it. Anything with an ASCOM Alpaca or INDI driver already works in Skyreach with no add-on at all.

## The file

```json
{
  "skyreachDevice": 1,
  "id": "example-wheel",
  "name": "Example five-slot wheel",
  "kind": "filterWheel",
  "link": { "serialBaud": 9600, "tcpPort": 4000, "replyEnd": "\r" },
  "identify": { "send": "N\r", "expect": "^N[0-9]+" },
  "commands": {
    "position": { "send": "P\r", "value": { "pattern": "^P([0-9]+)", "offset": -1 } },
    "select": { "send": "G{slot1}\r" },
    "slots": { "send": "N\r", "value": { "pattern": "^N([0-9]+)" } }
  }
}
```

- `kind`: `focuser` or `filterWheel`.
- `link`: `serialBaud` (9600, 19200, 38400, 57600 or 115200, always 8N1), `tcpPort`, `udpPort` (at least one of
  the three), `openDelay` (seconds to wait after opening, for boards that reset), `timeout` (seconds per reply,
  default 2), `replyEnd` (the character that ends a reply unless a command says otherwise).
- `identify`: sent once on connecting. If the reply does not match `expect`, the connection is refused, so a
  definition never drives the wrong device on a shared port.
- A command has `send` (one string, or up to four sent in order, where only the last is answered), an optional
  `reply` (`{"until": "#"}` or `{"count": 4}`), an optional `expect`, and a `value` when it reads something.
- `value`: `pattern` is a regular expression whose first group is the value. `radix` 16 reads hex, `signedBits`
  makes it two's complement, then `scale` and `offset` are applied. For yes or no readings, `equals` is the
  text that means yes. Without it any non-zero number is yes.
- Placeholders in `send`: `{position}` for `moveTo`, `{steps}` for `moveBy`, `{slot}` (0-based) and `{slot1}`
  (1-based) for `select`. Formats: `{position:05}` zero-padded decimal, `{position:HEX4}` and `{position:hex4}`
  zero-padded hex.
- Bytes above ASCII: each character is one byte, so `"¥"` sends the byte A5.
- Readings that send the same text share one reply, so a device with one status command is asked once.

| Kind | Required commands | Optional |
| --- | --- | --- |
| Focuser | `position`, `moveTo`, `halt` | `moving`, `temperature`, `moveBy`, `maxStep`, and `limits.maxStep` |
| Filter wheel | `position` (0-based after `offset`), `select` | `moving`, `slots`, and `limits.slots` |

Without a `moving` reading, the device counts as moving until it reports the position it was sent to.
Focuser moves are refused outside 0 to `maxStep`.

Skyreach lists every mistake in a file in plain words when it is opened. **Test this device** in the app connects, reads, makes a 20-step move and back (or one slot and back), and reports the step that failed. Set `"tested": true` only after that passes on the real device.
