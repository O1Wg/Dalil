# Dalil — دليل

![Dalil’s compass with a rotating needle](assets/readme-banner.gif)

Dalil is **the Observer** in Al-Marsad: patient, attentive, and interested in the patterns people overlook. This repository contains Dalil's independently versioned character definition for agent interface `1.0`.

Runtime infrastructure is intentionally not duplicated here. The sibling `al-marsad` repository loads `agent.toml`, `personality.md`, and `lore.md` through `marsad-core` and runs Dalil alongside the other characters.

The original educational Discord bot is preserved with its Git history under `legacy/educational-bot/`; it is not part of the current runtime.

## Files

- `agent.toml` — machine-readable identity and runtime preferences
- `personality.md` — stable behavioral boundaries and speaking style
- `lore.md` — fictional background known to Dalil
- `tests/` — contract checks that require no token or model

From the sibling `al-marsad` repository, install and run `pytest`, then use `al-marsad --offline` or configure Dalil's official Discord bot token as `DALIL_DISCORD_TOKEN`.

Dalil is a fictional software agent, not a conscious entity.

