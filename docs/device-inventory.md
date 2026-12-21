# Our devices and hosts vs existing HID standards — inventory and compliance plan

**Reviewed by the author on 2026-12-20**, as the survey of Dec 15, 2026
([Revision history](#revision-history)). A review may or may not have been sufficient.

Work plan item 2 ("gather what our repositories already propose and use") for HID, and the
list of pull requests to open **after the standard is reviewed** (work plan item 4).
Survey: shallow clones of each repository on 2026-12-15, searched for HID, I2C target,
serial and switch-output code and docs. "Seen" means found in code; "docs" means only
described. Nothing here has been run.

## 1. Existing HID standards that apply

| standard | what it covers | which of our devices |
|---|---|---|
| HID class spec + **HID Usage Tables** (USB-IF) | report descriptors; all usages below | all |
| Keyboard/Keypad page **0x07**, boot protocol; LED page 0x08 | typed keys; the actions as keys (MAPPING.md) | Chord / Chordasaurus, Sip-N-Puff, braille display |
| Generic Desktop **0x01**: Mouse 0x02, **Joystick 0x04**, Gamepad 0x05, Keyboard 0x06, D-pad 0x90–0x93, system menu 0x80s | pointer, sticks, gamepads | Sip-N-Puff, gaze mouse, braille display's joystick, power chair joystick |
| Generic Desktop **0x10 Assistive Control** *(confirmed in HUT 1.7)* | a collection usage for assistive devices | the candidate collection for our input devices (HID-BASIS.md §4) |
| Button page **0x09** | numbered buttons | all |
| Consumer page **0x0C** | menu, AC Home / Back | actions on media hosts |
| **Braille Display page 0x41** | braille cells (output), router keys, braille keyboard dots 1–8 and space, pan / rocker / joystick / d-pad controls, screen-reader controls | braille display; **Chord / Chordasaurus as a braille keyboard** |
| **Eye and Head Trackers page 0x12** *(page confirmed Dec 11; read its usages before relying on them)* | gaze and head-pose devices | Uno-Q eye / head tracking |
| Sensors page 0x20, incl. Android's head-tracker HID protocol (custom usage 0xE1) | head orientation to Android 13+ | Sip-N-Puff head mouse (IMU), head tracking |
| Haptics page **0x0E** *(scope: may require further review)* | simple haptic controllers | Chordasaurus's DRV2605L |
| Auxiliary Display page **0x14** | character displays | text terminals other than braille |
| Battery System 0x85 / Power 0x84; BLE Battery Service | battery level | battery devices |
| **HID over GATT** (Bluetooth SIG) | HID on BLE | Sip-N-Puff (planned), ESP32-S3 builds, Chord (three-state BLE) |
| **HID over I2C** (Microsoft; Linux `i2c-hid`) | HID on I2C for OS hosts | UNO Q hosts, braille display kit |
| USB VID/PID via **pid.codes** (VID 0x1209) | identity | all USB devices |

## 2. Inventory

| repository | role | what it does today (interfaces) | HID today | applicable standards | PR after review |
|---|---|---|---|---|---|
| **SipNPuff** | device | CircuitPython. `output_mode`: `encoder` (quadrature + buttons out to the Talker), XAC opto pulses, `mouse` (IMU pointer, puff/sip clicks, scroll). I2C target report v1 at 0x42 (per OIR §10). BLE HID in docs only | **seen:** `adafruit_hid` Mouse over CircuitPython's default composite (mouse + keyboard + consumer) | Mouse / Joystick choice; actions as keys (0x07); OIR v2 at 0x64; description feature reports; Sensors 0x20 head tracker (option); HID over GATT; pid.codes | custom `boot.py` descriptor from HID-BASIS; actions-as-keys mode; joystick mode; OIR v2 + `I`/`D`/`H`/`G`; compliance doc |
| **[Chordasaurus](https://github.com/mkadie/Chordasaurus)** (formerly chord_braille) | device | UNO Q chord keyboard that talks; USB device via FunctionFS (no `f_hid` in the kernel); BLE HID three-state, off by default; Wi-Fi and BLE ruled out for function (hall scale) | **seen:** boot keyboard, 63-byte descriptor (`aac/app/hidkbd.py`, identical in both), US-ASCII only | **Braille page 0x41 braille keyboard (dots 1–8, space)** as a second collection, as Apple's reference allows for composites: screen readers then take braille input directly, with no US-layout limit; I2C host of the braille display; pid.codes | add the braille-keyboard collection; descriptor feature reports; I2C host library for OIR / the display (braille-q) |
| **Uno-Q-Eye-Tracking** | device + host | gaze / head tracking harness; a CircuitPython board acts as the USB mouse; cursors matched to devices by USB product string (`Gaze Mouse L` / `R`) | **seen:** `adafruit_hid` Mouse | Mouse; Eye and Head Trackers 0x12; unique ID (DESCRIPTOR record 0x0A) | **match cursors by unique ID, not product string** (DESCRIPTOR.md §4.5 says hosts never depend on names); optional 0x12 page |
| **T-Rex_Talker** | host (AAC) | encoder port and buttons; Seesaw I/O; USB host for HID input on an optional daughterboard (docs) | none | USB HID host (keyboard, mouse, Braille output), OIR host | OIR host library; action mapping per MAPPING.md; HID host on the daughterboard; braille display output |
| **T-Rex_talker_interactive** | host (Fruit Jam) | polls several USB keyboards at once; sip-n-puff composites attached by a generic-HID fallback because they are not boot keyboards | host side (docs and code names) | descriptor-driven HID parsing | parse report descriptors instead of assuming boot keyboards; MAPPING.md actions |
| **Badgeware_Tufty** | host (badge) | OIR reference host (`capkit`), scans 0x64–0x67; Qw/ST Pad driver | none (I2C only) | OIR v2, `I` / `D` | move to report v2 and descriptions; optional `H`/`G` |
| **bunnyfeedingfrenzy** | host (game) | pygame / Android; mouse, touch, tilt + voice | consumes OS input | OS HID via SDL: keyboard, mouse, gamepad | accept gamepad / joystick and MAPPING.md keys |
| **Categorically_Obvious** | host (game) | mouse-driven word game | consumes OS input | keyboard / switch operation per MAPPING.md | keyboard and switch operable |
| **TRuCC** | host (game on the Talker) | AAC menu race game | none | the Talker's action mapping | follow MAPPING.md through the Talker |
| **MakeGoodPowerChair** | device + host | proportional joystick driver input; CAN to motor controllers | none | Joystick 0x04 for the *input device* only | document driver-input options; **any HID / OIR input that drives motion needs a safety review first** |
| **Esp32_p4_TTS** | output device | text over UART in, speech out; the P4's native USB is HID under factory firmware (unused) | none | the text-terminal class (display kind 3, speech); serial framing | adopt the serial text-terminal lines and the description |
| **Magic-Debugging-Device** | tester | RP2350B base + test boards | none | conformance tester (work plan item 6) | HID and OIR conformance tests: descriptor parse, sizes, CRCs, latching; synthetic analog traces (tremor, jerk, drift) on USB, I2C or CAN to test host filtering *(Dec 17)* |
| **Magic-Finger** | test tool | robotic key presser (plan only) | none | none | none |
| **LowCostAirIsolator** | sub-component | breath-path isolator; Hall sensing read over I2C (Seesaw) in the prototype | none | via the Sip-N-Puff | none |
| **SliderBoard** (public) | device | four slide potentiometers, an encoder and a screen on a Feather; built as the slider CAN simulator for the Jay Leno 1914 Detroit Electric dash bring-up, also a simple CAN simulator and a PC volume control. Working hardware, not yet reconfigured for special needs, useful for testing and learning as it is; today it sends vehicle CAN messages, which are not this standard's CAN framing | none yet | Slider 0x36 in a joystick collection; mouse or joystick by setting; actions from zones; OIR target at 0x64; a 3.5 mm switch input for a big button, rubber chicken or Sip-N-Puff click | first one-axis device built on HID-BASIS.md §4 (Sliders); test with bunnyfeedingfrenzy *(Dec 17)* |
| **open_braille_display_pcb** (private) | device | modular braille display kit | designed: Braille 0x41 + keyboard + mouse / joystick + description features (`fw/hid_descriptor.py`) | as designed | first device built on HID-BASIS.md |

Not surveyed: Smart-Neo-Pixel-Lamp-Ornament, AAC-Findability-Vocabulary-Research,
mkadie.github.io, the circuitpython fork. Also not surveyed, because no clone of them was
read: the ElderCare speech co-processor, the T-Rex Talker Watch, the Rubber Chicken
Challenge, the autofire device and the Fruit Jam daughterboard.

Retired, kept here for history *(the author, Dec 20, 2026)*: **MSPM0_Seesaw**, our firmware
that made a TI MSPM0 act as a Seesaw-compatible I2C target at 0x49, with a custom EVENT
FIFO, inside the Talker. It was a compatibility layer that we outgrew; going forward the
Talker uses just Seesaw. Its row was removed from the table above, and no pull request is
planned for it.

## 3. Findings worth acting on before the review

1. **Chordasaurus is a braille keyboard** and could expose the Braille
   page's braille-keyboard usages next to its boot keyboard. That removes its US-layout
   limit with screen readers that support HID braille.
2. **Uno-Q-Eye-Tracking identifies cursors by USB product string**, which the standard's
   matching rule forbids. Use a unique ID.
3. **No device sends the description yet.** All USB devices use CircuitPython's default
   composite or a fixed boot keyboard, and borrowed or default VID/PIDs. pid.codes IDs and
   custom descriptors are needed to comply.
4. **Hosts assume boot keyboards** (talker_interactive). A descriptor parser in the host
   library (work plan item 6) fixes this once for all hosts.
5. **BLE:** Chordasaurus ruled it out for function at hall scale and keeps it off by
   default. The standard should say the same for any device meant for events.

## 4. Pull-request plan (after the standard's review)

One PR per repository, each with a short `docs/STANDARDS-COMPLIANCE.md`, opened after the
author's review of the standard (README work plan item 4; the repository went public on
2026-12-20). Order: Sip-N-Puff and
Chordasaurus (devices that ship), then Badgeware_Tufty and the Talkers
(hosts), then the games, Magic-Debugging-Device tests, then the rest. Branch name proposed:
`standards-0.2-compliance`.

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-20 | Reviewed by the author, as the survey of Dec 15, 2026. Assistive Control 0x10 confirmed in HUT 1.7. The pull requests open after the author's review of the standard. Five things added to "Not surveyed". chord_braille is now Chordasaurus. The five findings stand as findings of Dec 15 | The author's rulings in the review |
| 2026-12-20 | MSPM0_Seesaw retired: its row removed, a note kept | The author: a compatibility layer that was outgrown |
| 2026-12-15 | First survey, from shallow clones; nothing was run | Work plan item 2 |

A review may or may not have been sufficient. Parts that may require further review are
marked where they stand.
