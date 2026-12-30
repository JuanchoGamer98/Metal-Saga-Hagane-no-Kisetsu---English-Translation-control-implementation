# Project Metal Saga — English Translation v1.0 RC6

An unofficial English fan translation of **Metal Saga: Hagane no Kisetsu** (Nintendo DS, Japan), with D-pad and button controls alongside the original touch controls.

**Release candidate** · [Download the BPS patch](MetalSaga_EN_v1.0.0-rc6.bps?raw=true) · [Installation](#installation) · [Button guide](CONTROLS.md)

The main script pass is complete. A full playthrough and final language review are still in progress.

## Screenshots

| Title Screen | Story Dialogue |
| :---: | :---: |
| ![Title Screen](01-title-screen.png) | ![Story Dialogue](02-story-dialogue.png) |

| Name Entry | Stormstone |
| :---: | :---: |
| ![Name Entry](03-name-entry.png) | ![Stormstone](04-stormstone.png) |

## Graphic Improvements

| Uppercase | File Selection |
| :---: | :---: |
| ![Uppercase](uppercase.png) | ![File Selection](file-selection.png) |

### Quick Save

The orange bar follows your selection. Press Up or Down to change your answer and A to confirm.

| Quick Save · Yes | Quick Save · No |
| :---: | :---: |
| ![Quick Save · Yes](quick-save-yes.png) | ![Quick Save · No](quick-save-no.png) |

### Minigames

| Punch Slots | Tank Blast |
| :---: | :---: |
| ![Punch Slots](punch-slots.png) | ![Tank Blast](tank-blast.png) |

### English Closing Credits

The scrolling credits use Latin lettering across all 11 graphics. [Compare the original and English versions](credits-comparison.png) or [review the staff names](CREDITS.md).

The screenshots come from DeSmuME. Quick Save and the minigames were tested in isolation. [Screenshot details](SCREENSHOTS.md)

## Features

- English story dialogue, NPC conversations, side events, battle messages and item descriptions.
- English names for weapons, vehicle equipment and monsters.
- D-pad navigation for connected map destinations, elevators, rental lists and supported menus.
- Button controls for Punch Slots and Tank Blast. Press L + R together to toggle the optional pointer for touch targets.
- A romanized title screen and a Latin keyboard with uppercase letters, lowercase letters, digits and punctuation.

## Changes in v1.0 RC6

| Area | Change |
| --- | --- |
| Name entry | Two tabs, ABC and abc, replace the four earlier layouts. |
| Case selection | L or X selects uppercase. R or Y selects lowercase. |
| Key selection | A blue highlight replaces the red triangle on both tabs. |
| Touch input | Tapping a character moves the highlight to that key. |

Move with the D-pad, press A to type, B to erase and Start to finish. Both tabs include numbers and symbols. Existing saved names stay as entered.

## Installation

1. Back up your save and prepare a clean dump of the Japanese cartridge (64 MiB, CRC32 `09D9E5F1`).
2. Open a BPS patcher such as [ROM Patcher JS](https://www.marcrobledo.com/RomPatcher.js/).
3. Select the clean game and [MetalSaga_EN_v1.0.0-rc6.bps](MetalSaga_EN_v1.0.0-rc6.bps?raw=true). This patch includes all previous changes. Apply it once to the original game.
4. Save the result under a new filename and check that its CRC32 is `1D3EF60F`.
5. Start the game normally. To continue a previous playthrough, use a copy of your in-game save and match its filename to the patched game if required by your emulator. Avoid loading save states from an older build.

For offline installation, download the repository ZIP, extract it and run the following command from that folder with Python 3.8 or later. The included patcher checks both input and output and refuses to overwrite an existing file.

```sh
python apply.py "original.nds" "MetalSaga-EN.nds"
```

## ROM checksums

| ROM | CRC32 | SHA-256 |
| --- | --- | --- |
| Japanese original | `09D9E5F1` | `bb81592efc88b858eae956520ebff5676c792880d71b0d3e3ae8dc0f97fb329a` |
| English v1.0 RC6 | `1D3EF60F` | `6a7d7d44907910884e41cbe11ee49adef75ab76b4f234dbc8a02820916406edb` |

[Patch and file hashes](SHA256SUMS.txt) · [Verification results](VERIFICATION.txt)

## Coverage and verification

- The patch reproduced the tested RC6 image byte for byte. All 6,826 named files passed bounds checks.
- A scan of 12,658 text references across 291 PYS files found no remaining kana or CJK ideographs in those strings. This count includes repeated lines.
- In DeSmuME, the blue highlight was checked at all 50 positions on both keyboard tabs. The test continued into Stormstone.

**Known issues.** Some names vary between scenes, including Surge/Sarge. Some vehicle descriptions run together, and 16 staff name readings are provisional. Late quests, full minigame runs, save compatibility and the ending still need testing. See the [test log](QA.md).

## Reporting issues

Open a GitHub issue with the patch version, device or emulator version, location, character and steps to reproduce the problem. Include the exact line or a screenshot for translation issues. For control problems, mention whether you used buttons, touch or pointer mode. Mark spoilers and leave ROM files out of reports.

## Contributors

| Contributor | Role |
| --- | --- |
| [JuanchoGamer98](https://github.com/JuanchoGamer98) | Project founder and lead, gameplay review, control design and device testing |
| ChatGPT (OpenAI) | English translation, ROM hacking assistance, graphics, control implementation and verification |

## Acknowledgements

Thank you to everyone testing the patch. Screenshots of dialogue, menu selections and controller issues help us reproduce problems on both screens.

## Rights and distribution

This independent fan project has no affiliation with the original developers or publishers. The original game and artwork belong to their respective owners. The repository includes a differential BPS patch, a patching tool, screenshots and documentation. No game ROM is included.
