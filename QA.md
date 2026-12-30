# v1.0.0-rc6 name entry

Verified output CRC32 `1D3EF60F` using the included patcher. Tested in DeSmuME from a new game. Sampled the blue highlight at all 50 positions on each of the two tabs with D-pad navigation. Used R for abc and L for ABC, entered letters, a digit and punctuation, deleted one character and touched a lowercase letter. Tapping the former tab positions left the active tab unchanged. Confirmed the name and reached Stormstone. Physical hardware and melonDS still need independent testing.

# v1.0.0-rc5 title and Latin keyboard

Patched output CRC32 `2ADAFC40`. Verified the 256 x 192 title screen in DeSmuME on a normal boot. Typed Ab1, deleted the digit, checked all four tabs with buttons and touch, confirmed Ab and reached Stormstone. Original game save encoding is retained. Physical hardware and the complete story remain untested.

# v1.0.0-rc4 Quick Save

Rebuilt from the clean Japanese game and verified the patched CRC32 `69D6A6D4`. RC4 changes the selection highlight in the Quick Save confirmation only.

In DeSmuME, a temporary RAM jump opened Help directly, so the top screen in these captures is blank. Pressing A opened the confirmation with Yes highlighted. Down moved the orange bar to No and Up returned it to Yes. The black arrow was absent in all three frames. The jump is absent from the patch. This test stopped before writing a save. Physical hardware and a full playthrough remain unverified.

# v1.0.0-rc3 controls

## Tested in DeSmuME

- Normal boot and new game using buttons. Selected ABC, entered characters, deleted one, confirmed the name and reached Stormstone. Switched the optional pointer on and off in the opening. Verified stylus input independently on the name screen.
- For targeted tests, the emulator jumped directly into game routines with temporary RAM values and test funds. These jumps and funds are absent from the patch. This tests each screen independently of story access, save progression or return to the original map.
- Punch Slots accepted a bet and stopped reels using A and the individual shortcuts. Checked the exit transition with B. Tank Blast moved and fired, reducing ammunition from 30 to 29.
- Selected rental rows and exercised confirm and cancel in the available lists. Some vehicle bay descriptions run together.
- Typed and erased password characters. In a separate door terminal, X brought up the mouse, the D-pad moved it and A switched the highlighted option from CLOSE to OPEN. The isolated password test used dummy data and showed stray pixels on the upper screen. Check it in a real quest.

## Automated checks

- Reapplied the cumulative BPS and verified 6,826 filesystem entries. The expected output CRC32 is `119592F3`.
- Simulated 1,827 map cases plus modal, tank, tab and elevator checks. Two map resources match the paired elevator layout, e00elev00 and e00elev01.
- Simulated pointer activation, press, drag, release and exit at 52 calls to the shared input routine. This checks event generation. Each screen still controls how it handles events and renders the pointer.

## Open checks

Test the 100-fish conveyor in Toro, all computer and password variants, both elevator layouts in play, minigame outcomes and retries, NPC and vehicle interactions, battle targeting and save continuity on handheld hardware. Full story completion and the prior outstanding credit readings remain open.

---

## Prior v1.0.0-rc2 validation

Reconstructed the complete game from the clean Japanese image with two patch decoders. The expected CRC32 is `67CEDF1C`. Only the bitmap data of ending00 through ending10 changed relative to RC1. Checked the reassembled strip against all 72 source rows, including those spanning two files. See [credit readings](CREDITS.md). In-game scrolling and final timing still require a playthrough.

## Prior v1.0.0-rc1 test report

## Results

| Check | Result |
| --- | --- |
| Patch reconstruction | Two decoders produced identical 64 MiB outputs. The bundled patcher rejected a patched source. |
| DS filesystem | All 6,826 named files matched a separate ndspy parse. Allocation table unchanged from v0.1.27. |
| Story and NPC scripts | 291 PYS files, 12,658 string references including duplicates. All offsets and control-token sequences retained from v0.1.27. No kana or CJK ideographs detected in these strings. 16 references retain symbols, arrows or spacing. |
| Text width | No PYS line exceeded 32 characters in a heuristic check using five characters for common variable substitutions. Actual item names can be longer. |
| Names | Checked offsets, terminators and ASCII encoding for 550 human items, 432 vehicle entries, 272 monster entries and 44 application entries. |
| Descriptions | 982 item and 46 skill descriptions checked for termination, encoding and line length. |
| Item and skill scripts | 184 files checked for non-ASCII text outside comments. |
| Minigames | Inspected graphics from Tank Bang Bang and Punch Slots and checked item descriptions. Gameplay pending. |
| Simulated ARM tests | Passed 1,827 map navigation cases and test groups for modal dialogs, tank items, tabs and elevators. |
| DeSmuME | Booted the patched image, started a new game, used touch input and A, advanced through the opening conversation in Stormstone and reached the house. Screenshots are from this run. |

Automated text checks cannot establish translation accuracy, complete quest coverage or pixel fit. RC5 replaces the earlier Japanese keyboards. Two original combat templates contain the literal strings `MonMame` and `ItemName`. Their runtime use is unconfirmed. Report any visible placeholder.

## Before marking stable

- [ ] Play the main route through the ending and check late switches, floor choices and credits.
- [ ] Check optional objectives, including Shilling and Tsurisoge, Dr. L's tank design and the four-word clue.
- [ ] Test long item names in stores, weapon targeting, loot, stat increases, repair and tank equipment.
- [ ] Check Sunken City routing, the last inventory row and Swap, elevator selection and quick save with buttons and touch.
- [ ] Play both minigames through win, loss, retry and exit.
- [ ] Verify save and reload on melonDS and a target handheld.
