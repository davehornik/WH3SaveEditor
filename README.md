![Banner](assets/banner.png)


A savegame editor for **Total War: WARHAMMER III** — supports both **singleplayer** (`.save`) and **multiplayer** (`.save_multiplayer`) campaign saves.

## Features

- Opens, edits and re-saves WH3 campaign saves (ESF `0xABCB` format with LZMA-compressed campaign data)
- **Multiplayer → Singleplayer conversion** — continue any co-op campaign solo! Pick your co-op save, choose which player to continue as, and the tool creates a regular singleplayer save: your faction stays playable, your partners' factions are handed to the AI, the campaign world stays untouched. Works with 2+ player campaigns, older-patch saves, and both host and client copies — no mod required, nothing installed into the game
- **Readable names everywhere** — characters, factions, units and settlements show their real in-game names (resolved from your game's localisation packs), not `wh3_dlc27_nor_sayl` keys
- **Overview** — rename your save, see campaign, game version, mod list with Steam Workshop links, and edit player treasuries in one click
- **Factions** — all factions with editable treasury
- **Characters** — lords & heroes including the recruitment pool: rank, XP and unspent skill points (all editable), with role detection (army / hero / caravan / garrison / recruit pool)
- **Units** — every unit of every army: strength, max size, rank, experience (editable), grouped and filterable by army — plus one-click **Heal army**, **Restore movement**, **Max rank army** and **Remove unit**
- **Armies** — the roster of any army, convoy or garrison as unit cards with the game's own card art (read straight from the game packs), strength bar and rank; click a card for Heal / Set rank / Max rank / Duplicate / Remove, select several with Ctrl+click or a selection rectangle, and **add units** with the "+" card: searchable list of templates (your faction's units or any unit in the world), recruited at full strength and any rank you choose
- **Restore movement** — an army that has used up its movement can march again in the same turn: the Armies tab shows how much movement each army has left and refills it with one click (lord, embedded heroes and all units; works for convoys too)
- **Repair a converted save** — fixes saves converted with v1.2–1.2.2 that hang at end of turn (stale "human player" flag on the removed players' factions); detected automatically on load
- Faction flags and lord portraits from the game throughout the UI
- **Diplomacy** — relations between any two factions: war / peace / alliances via a color-coded picker, treaties (non-aggression pact, trade rights, military access) and experimental vassal/master editing
- **RAW data** — full lazy tree of the entire save (28M+ nodes) for advanced edits
- **5 UI themes** — Obsidian & Amber, Forge, Parchment & Seal, Dark Parchment, Blood Throne — switchable live in Settings, plus compact/airy table density
- English & Czech UI, quick-open list of your recent saves, guided first-run setup, built-in update notification
- Verified in game: money, XP, ranks, skill points, unit strength, save renaming and MP→SP conversion all survive loading and re-saving

<br/>

<sub>(Since I am taking names from game language, I didn't bother changing mine for screenshots to EN from CZ)</sub>

![Welcome screen](assets/screen_obsidian.png)
![Units screen](assets/screen_parchment2.png)
![Units screen](assets/screen_parchment4.png)
![Diplomacy](assets/screen_parchment3.png)
![Overview screen](assets/screen_parchment.png)
![Tools screen](assets/screen_parchment_dark.png)

## Download & first run

1. Download `WH3SaveEditor.exe` from the [latest release](https://github.com/davehornik/WH3SaveEditor/releases/latest)
2. Run it — pick your language; the app finds your save folders automatically
3. Edit, hit *Save as…*, load it in the game

> [!IMPORTANT]
> **Always keep a backup of your original save.** The editor never overwrites your files on its own (*Save as…* creates a copy), but a backup costs nothing and saves campaigns.

## Windows SmartScreen / antivirus warning

> [!WARNING]
> This app is **not code-signed** (certificates cost money), so Windows SmartScreen may show *"Windows protected your PC"* — click **More info → Run anyway**. Some antiviruses occasionally flag PyInstaller-packed executables as false positives — the original SaveParser had the same issue.

**Don't want to trust a random .exe?** Totally fair — the **full source code is right here in this repository**. Review it and build it yourself in a few commands: see [BUILDING.md](BUILDING.md). (Plain Python + PySide6, one PyInstaller command.)

## Source code & license

The complete source is published in this repo for transparency and security review under a **source-available license**: you may read it and build it for personal use, but redistribution, modification, derivative works (including AI-assisted ports to other languages) and commercial use are prohibited. **Pull requests are welcome** — forking in order to propose a fix is explicitly allowed, and contributors are credited in the release notes. See [LICENSE.md](LICENSE.md) for the exact terms — and if you'd like to do something the license doesn't allow (translations, packaging, …), just ask.

## Compatibility

- Total War: WARHAMMER III, tested on patches 8.1.x and 9.0.3 (Immortal Empires), singleplayer and multiplayer saves
- Older-patch saves (ESF `0xABCA`) load and convert fine — verified on campaigns back to WH3 6.0

## Credits & inspiration

- **[SaveParser](https://sourceforge.net/projects/saveparser/)** by [RoninX](https://sourceforge.net/u/roninx2807/profile/) — the original savegame editor for older Total War titles that inspired this tool (WH3 was never supported there)
- **[EditSF fork by xADDBx](https://github.com/xADDBx/EditSF)** — first public editor supporting the WH3 `ABCB` codec
- **[RPFM](https://github.com/Frodo45127/rpfm)** by Frodo45127 — reference implementation of the ESF format
- **[REA — Reverse Engineer Anything](https://github.com/morluto/rea)** by morluto, on top of **[Ghidra](https://ghidra-sre.org/)** — the reverse-engineering toolchain used from v1.2.4 on to read the game's own save (de)serializers: the `IDLE_HUMAN` player state, the two's-complement integer encoding, the unit-id counter and the campaign AI's unit mirror that makes *Add unit* possible all come from decompiling `Warhammer3.exe` this way
- Thanks to the Total War modding community for keeping the format knowledge alive

  
# Roadmap

> [!NOTE]
> Plans and ideas for future versions. No promises, no dates — this is a hobby project. 🙂
> Have a feature request? Open an issue!

## Next up (v1.4)

- [ ] **Units from the game database** — add units your faction can recruit even when nobody in the world fields them yet (today's templates are units that already exist somewhere in the save)

- [ ] **Player roster editing for multiplayer saves** — add a player to a running co-op campaign, let one drop out and return later, or turn a solo campaign into a co-op one (the most requested feature so far)
- [ ] **Faction resources** — edit pooled resources such as Blood Kisses, schematics, supplies etc.
- [ ] **Save doctor** — structural validation of a save (detects truncated/corrupted files and says exactly where), plus diagnostics for the most common "corrupted save" causes: missing mods and game version mismatch (both are stored in the save header)
- [ ] **Patch guard** — warn when a save comes from a newer game version than the editor was tested on

## Planned

- [ ] **Territory & cities** — regions, provinces, buildings and garrisons: view & edit owners, building slots, construction progress
- [ ] **Character respec** — reset spent skills and refund skill points
- [ ] **Save diff** — compare two saves and show what changed (also useful for repairing a broken save from a healthy autosave)
- [ ] **Search in RAW tree** — find nodes and values in the full save structure

## Ideas / maybe someday

- [x] ~~Adding new units to armies~~ — done in v1.3.0 (unit-ID counter and the campaign AI's unit mirror found by reverse engineering the game); units nobody in the world has yet (from the game database) are the next step
- [ ] Editing of array values and coordinates (e.g. teleporting armies)
- [ ] Diplomacy extras: reputation/treachery cleanup, war coordination targets
- [ ] More UI languages (translations are simple JSON files — contributions welcome)
- [ ] Code-signed releases (no more SmartScreen warning)
- [x] ~~Publishing the full source code~~ — done! Source-available in this repo since v1.2.1

## Done

- [x] **v1.3.1** — **Restore movement** for armies and convoys (requested on Nexus Mods): remaining movement shown on the Armies tab, one click refills it for the lord, embedded heroes and every unit; armies the game itself has locked in place are left alone
- [x] **v1.3.0** — **Add unit** (clone any unit of your faction, or of any faction in the world, into an army with a fresh id and its campaign-AI mirror — found by reverse engineering the game and a crash dump; verified through battles, turns and AI attacks), new **Armies** tab with unit cards from the game's own art, multi-select and bulk actions, searchable add-unit dialog with rank selection, faction flags and lord portraits everywhere, **Repair a converted save** for the end-of-turn hang of v1.2–1.2.2 conversions, Remove unit now cleans the AI mirror too
- [x] **v1.2.4** — MP→SP conversion no longer reports "Done" with an empty path when a player had already left the game (the save marks such a faction `IDLE_HUMAN`, a third state the converter didn't know; GitHub issue #2), conversion errors are now reported properly, faction-id arrays are written with the game's own size-dependent encoding, and compact negative 32-bit integers are decoded with the correct sign convention (verified against the game's serializer code)
- [x] **v1.2.3** — fixed MP→SP conversion leaving the other players' factions "waiting for a human" at end of turn (the human/AI flag is stored twice in the save; thanks to LuxInTenebr1s for the root cause and HueTheCoder for the repro), exe now carries Windows version info, pull requests explicitly allowed by the license
- [x] **v1.2** *(includes everything planned for v1.1 — it was tested so quickly that both versions shipped as one release)* — **Multiplayer → Singleplayer conversion** (continue co-op campaigns solo, verified across campaigns, patches, player counts and host/client copies), **readable in-game names** for characters/factions/units/settlements, **5 UI themes** with live switching and table density options, army tools (heal / max rank / remove unit), converted-save naming, update notification, and fixes: rare *"decompressed size mismatch"* load failure (~1–2 % of saves), save-folder detection for SP-only players, max rank no longer touches lords/heroes
- [x] **v1.0** — first public release: faction treasuries, characters (rank / XP / skill points), units (strength / rank / experience), diplomacy (relations & treaties, experimental vassals), save renaming, mod list with Workshop links, RAW tree editor, EN/CZ interface, verified in game on WH3 8.1.x (singleplayer & multiplayer saves)

  
## Legal

Unofficial fan tool, not endorsed by SEGA, Creative Assembly or Games Workshop. *Total War: WARHAMMER* is their property. Use at your own risk — always back up your saves.
