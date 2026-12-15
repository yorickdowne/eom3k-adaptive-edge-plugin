# Adaptive Edge

A plugin for Maus-Tec's Edge-o-Matic 3000 sexual wellness device.

You become more sensitive as an edging session goes on. Settings that felt right at the
start can be too much an hour in, and that's when a ruined orgasm happens. Adaptive Edge
makes the session gentler as it goes, in small steps. Every few edges it:

- lengthens the edge delay (the rest after each edge),
- lowers the arousal limit, so the device stops earlier,
- optionally lowers the maximum motor speed.

Each step is a percentage of your own setting, and each value stops at a limit you choose.
Nothing ever steps back during a session. When you press Stop, your own settings are put
back.

This is an independent project, not made or supported by Maus-Tec.

## Requirements

An Edge-o-Matic 3000 with plugin support: firmware 2.1.x (tested on 2.1.0-rc.1).

## Install

1. Download `adaptive-edge-<version>.zip` from the
   [latest release](https://github.com/yorickdowne/eom3k-adaptive-edge-plugin/releases/latest).
2. Unzip it into the `plugins` folder on the device's SD card. This creates
   `plugins/adaptive-edge/`.
3. Put the card back, then enable Adaptive Edge on the device.

To check the download, compare it with the `.sha256` file:
`sha256sum -c adaptive-edge-<version>.zip.sha256`.

## Use

1. Set the edge delay, arousal limit and max motor speed you like as usual.
2. Start an automatic edging session (tested with Depletion mode).
3. At the first edge the plugin reads your settings. From then on it adjusts them every
   few edges.
4. Press Stop to end the session. Your own settings are written back.

To start over from your own settings mid-session, press Stop and start again.

With the defaults and a 60 s edge delay, every 2 edges the delay grows by 6 s and the
arousal limit drops by 2% of your setting. After 16 edges the delay is 108 s, and an
arousal limit of 200 has become 168.

## Settings

| Setting | Default | Range | What it does |
|---|---|---|---|
| Edges per Step | 2 | 1–5 | How many edges between adjustments |
| Delay Step (%) | 10 | 0–100 | Edge delay increase per step, as a % of your delay. 0 turns it off |
| Max Delay (x yours) | 5 | 1–10 | The longest the delay gets, as a multiple of your delay |
| Arousal Limit Step (%) | 2 | 0–20 | Arousal limit decrease per step, as a % of your limit. 0 turns it off |
| Min Arousal Limit (%) | 60 | 10–100 | The lowest the arousal limit gets, as a % of your limit |
| Max Speed Step (%) | 0 | 0–20 | Max motor speed decrease per step, as a % of your max speed. 0 (the default) leaves the speed alone |
| Min Max Speed (%) | 60 | 10–100 | The lowest the max speed gets, as a % of yours |

## Good to know

- **Always end a session with Stop.** If the device loses power or the plugin stops
  mid-session, the adjusted values stay in the device's settings. The next session then
  treats them as yours. Check your settings in the menu after a session that didn't end
  with Stop.
- If you turn the arousal knob mid-session, the plugin's next step overrides it.

## Building from source

The plugin is written in MTP and built with the
[Maus-Tec SDK](https://github.com/MausTec/mt-sdk), pinned in `package.json`. You need
Node.js 20 or later and Python 3.

```bash
npm ci                         # install the pinned SDK
npm test                       # run the tests in tests/
npm run build                  # compile plugin.mtp to plugin.json and count its tokens
npm run package                # write dist/packages/adaptive-edge-<version>.zip
```

The device silently refuses plugins above about 1215 JSON tokens, and plugins close to
that limit misbehave. `token-count.py` fails above 1000.

## Releasing

1. Set `@version` in `plugin.mtp`, for example `"0.2.0"`, and push.
2. On GitHub, create a release with a new tag `v0.2.0` and publish it.

The release workflow runs the tests and checks the token count. It then packages the
plugin, adds this README and the license to the zip, and attaches the zip and its checksum
to the release. It fails if the tag doesn't match `@version`.

## License

MIT. See [LICENSE](LICENSE).
