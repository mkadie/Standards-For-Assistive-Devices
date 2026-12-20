> **Reviewed by the author on 2026-12-20**, as the survey of Dec 4, 2026
> ([Revision history](#revision-history)). A review may or may not have been sufficient.

# Existing standards and what to take from them

A first survey, made 2026-12-04, for issue "Survey related standards".

**This is the survey of Dec 4, 2026, kept as a record** *(author, Dec 20)*. What came later
lives elsewhere: IEEE 11073-20601, SAE J1939, the proposal to use HID over I2C and Open
Board Format are in [HID-BASIS.md](../standards/HID-BASIS.md) and in the paper
([communication-standards-paper.md](communication-standards-paper.md)).

Each entry says what the standard is and how it relates to OIR (`standards/OIR-I2C.md`).
The verdict is a **proposal**. Facts marked *(may require further review)* come from memory or secondary
sources and must be checked against the primary document before the standard relies on
them.

| # | standard | what it is | relation to OIR | proposed verdict |
|---|---|---|---|---|
| 1 | **USB HID + HID Usage Tables** (usb.org) | the universal keyboard, mouse and gamepad protocol; every OS has drivers | OIR reuses the keyboard usage IDs (page 0x07) for its action → key mapping and for typed keys | **Adopt as the baseline** of [MAPPING.md](../standards/MAPPING.md): every input is identified by its HID usage. Use the numbers, link the USB-IF documents ([ip-notes.md](ip-notes.md) §2). |
| 2 | **HID over I2C** (Microsoft, v1.0; ACPI ID `PNP0C50`) | real HID on I2C, used for laptop touchpads and keyboards; inbox drivers in Windows 8+ and Linux (`i2c-hid`) | does the same job as OIR, but needs descriptors, a register protocol and an interrupt line, which is too much for small MicroPython hosts | **Bridge, don't replace.** Keep OIR's semantics HID-compatible. Consider an optional "HID-over-I2C mode" for hosts with an OS (Linux boards such as the UNO Q). *Superseded Dec 19: HID-BASIS.md §8, open point 26.* |
| 3 | **3.5 mm switch jack** (de facto AT standard) | mono plug, normally-open switch between tip and sleeve; stereo jacks carry two switches; standard headphone splitters do not work for this | the simplest "device": one action per switch | **Adopt.** Write a switch profile: which action each jack carries, and how to give an OIR device switch outputs (opto-isolated, as the SipNPuff XAC output already does). |
| 4 | **Xbox Adaptive Controller (XAC)**; the author confirmed this is what "XDA" meant | 19 × 3.5 mm jacks, each one controller input; a switch closes a circuit to ground against a pin read at about 1.8 V; remapping in the Xbox Accessories app | a host with switch inputs | **Adopt** as a target. Add an "action → XAC jack" table to the mapping. Never drive 3.3 V into the jacks; use opto or open-drain outputs. |
| 5 | **W3C Gamepad API, "standard" mapping** | browser gamepad layout: 4 axes, up to 17 buttons in a fixed order (indices checked Dec 20, 2026 against the Working Draft of 19 November 2026: d-pad 12–15, centre 16) | OIR's gamepad column | **Adopted** for the gamepad column. |
| 6 | **Adafruit Seesaw** (I2C peripheral framework) | open register protocol (module + function bytes); the Mini I2C Gamepad QT (address 0x50: 2-axis stick + 6 buttons) uses it, with drivers for Arduino, CircuitPython and Linux (`adafruit-seesaw` gamepad driver) | an existing, widely supported I2C input device protocol | **Strong candidate.** Add a "Seesaw gamepad compatibility" option, so an OIR device can also appear as a Gamepad QT and existing drivers work unmodified. Weigh it against OIR's one-plain-read simplicity (Seesaw needs a register write before each read). |
| 7 | **ISO/IEC 13066** (IT–AT interoperability) | requirements for interoperability between IT and assistive technology, centred on accessibility APIs | software / OS level, not a wire format | **Cite** in the rationale. Not a wire-level input. |
| 8 | **Platform switch access** (Android Switch Access, Apple Switch Control) *(may require further review)* | the OS lets the user drive the whole UI with one or more switches, which arrive as keyboard keys or switch-interface buttons | an OIR → USB / Bluetooth HID bridge makes any OIR device a switch for these | **Use** through the HID mapping. Document which keys each platform takes by default. |
| 9 | **Existing I2C keypads / joysticks** (M5Stack CardKB, SparkFun Qwiic Keypad and Qwiic Joystick, BBQ10 keyboard) *(details may require further review)* | each has its own address and report format | they show the problem: every one needs its own driver | **Learn from** them. Possibly have hosts read one or two of them as OIR equivalents. |
| 10 | **Makers Making Change open designs** (Neil Squire Society): LipSync, **OpenAT Joysticks** (Oak, Birch, Redwood, Forest Hub, Ivy Nunchuck adapter) | community-built AT; USB HID and 3.5 mm outputs; built by volunteers, the requester pays for materials (OpenAT materials about $75; Forest Hub about $55–100, as read on Dec 4) | devices the eco-system must interoperate with | **Align**: make our devices drop-in compatible at their jacks and USB, and propose OIR to them. |
| 11 | **Linux Gamepad Specification**, **SDL3 gamepad API** / SDL_GameControllerDB, **Android `KeyEvent`** | positional button names (south / east / west / north); a zlib-licensed community database of real controllers *(may require further review)* | the gamepad column of OIR | **Adopt** positional names. **Reference** (not copy) the database. Mapped in [../standards/MAPPING.md](../standards/MAPPING.md) §5; IP in [ip-notes.md](ip-notes.md). |
| 12 | **Console controller protocols** (Xbox, PlayStation) | licensed, with authentication chips; Xbox blocks unlicensed USB accessories (late 2023) | closed | **Mapping listed** (MAPPING.md §5), **protocol not re-implemented**. Reach consoles through the XAC's open jacks ([INTERFACES.md](../standards/INTERFACES.md) §8). |
| 13 | **Badgeware input** (Pimoroni Tufty 2350 / Badger / Blinky): the `badge` button API and the **Qw/ST Pad** I2C gamepad of the STEM kit | documented in Pimoroni's Badgeware docs and firmware; details in the section below | the host we test on. The Qw/ST Pad is the input device Badgeware apps already know how to read | **Report** (below). **Take** four ideas into the standard: the four per-frame queries, named actions, hot-plug retry, a device that shows its address. **Candidate**: an OIR device that can also answer as a Qw/ST Pad, so Badgeware games that support the pad work unmodified ([INTERFACES.md](../standards/INTERFACES.md) §6b). |

## Badgeware (Tufty 2350) input, as documented

Read 2026-12-04 from Pimoroni's own sources: [badgeware-docs](https://github.com/pimoroni/badgeware-docs)
(commit 1fb181c, 2026-08-26) and the [tufty2350 firmware](https://github.com/pimoroni/tufty2350)
(commit ee84772, 2026-09-23). The badge runs firmware bw-1.29.0.

**On-board buttons.** Five on the front, **A, B, C, UP, DOWN**, and **HOME** on the back
(HOME resets to the launcher). Apps read them through `badge`, once per frame (each
`badge.update()` / `run(update)` tick):

| query | meaning |
|---|---|
| `pressed(b)` | went down this frame |
| `released(b)` | went up this frame |
| `held(b)` | is down now |
| `changed(b)` | pressed or released this frame |

With no argument, each query returns the **list** of buttons in that state. That settles
an assumption `capkit` had made.

**No fixed meanings.** The docs give buttons no standard roles. Their own examples
disagree:

* the menu example uses UP / DOWN to move;
* the snake example steers with UP / DOWN / **A = left / C = right**;
* the platformer tutorial uses **A = left, B = right, C = jump**;
* the stock launcher uses A / C for left / right and B to open.

So each app invents its mapping. That is the gap MAPPING.md fills. The **launcher /
snake convention** is the common one (A = LEFT, C = RIGHT, B = SELECT), and `capkit` follows it.

**Named actions.** The platformer tutorial teaches a `controls` dictionary
(`MOVE_LEFT`, `JUMP`, …) filled each frame from the badge buttons *or* the gamepad, so the
game asks for actions, not buttons. That is our action layer, taught to every Badgeware
beginner.

**Qw/ST Pad (STEM kit gamepad).** The docs describe it only in the game tutorial. The
API reference does not cover it.

| | |
|---|---|
| hardware | a **TCA9555** 16-bit I/O expander on the Qw/ST port; 10 buttons and 4 LEDs |
| buttons | d-pad **U D L R**; action **A B X Y**; system **+ −** (the docs call them "directional, action, and system buttons") |
| addresses | **0x21** (default), **0x23, 0x25, 0x27**, chosen on the pad; up to four pads per bus |
| address shown | at start-up the driver lights LED 1–4 for the address in use (`show_address=True`) |
| protocol | TCA9555 registers: the host writes the configuration, polarity and output registers, then reads 2 bytes from `INPUT_PORT0`. Bit for each button: U 1, L 2, R 3, D 4, − 5, + 11, B 12, Y 13, A 14, X 15 (`qwstpad.py`) |
| host pattern | the tutorial re-reads the pad every frame, catches `OSError` when it is unplugged, and looks for it again on the next frame, so pads can be plugged in mid-game |

*Gap found:* the tutorial calls `qwstpad.Gamepadhelper()`, `pad.update_buttons()` and
`pad.held("L")`. The public `qwstpad.py` (firmware ee84772, and every branch and tag) has
only `QwSTPad.read_buttons()`. Check on a bw-1.29.0 badge which API is really there
before relying on either *(may require further review)*.

**Assessment.**

* *Good, and taken into the proposed standard:*
  * the four per-frame queries: host drivers SHOULD offer pressed / released / held /
    changed per action, like the host's own buttons (OIR §9);
  * named actions;
  * hot-plug retry: already OIR §4;
  * a device that shows which address it is on at power-up (OIR §3).
* *Report only:* the Qw/ST Pad is a raw I/O expander, not a report protocol. It has no
  version, no latching (a press shorter than one frame is lost), no pointer and no info
  block. Its button labels follow no positional standard, and the positions of A / B / X / Y
  on the pad are *(may require further review; check on a pad)*.
* *Candidate:* because Badgeware games already support it, an OIR device MAY also answer
  as a Qw/ST Pad, by emulating the TCA9555 registers it uses ([INTERFACES.md](../standards/INTERFACES.md) §6b).
  Same idea as the Seesaw option.

## Sources

* HID over I2C: [Microsoft, HID Over I2C Protocol Specification](https://learn.microsoft.com/en-us/previous-versions/windows/hardware/design/dn642101(v=vs.85)); [Architecture and overview](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/architecture-and-overview).
* Seesaw gamepad: [Adafruit Gamepad QT guide](https://learn.adafruit.com/gamepad-qt?view=all); [Linux device-tree binding](https://www.kernel.org/doc/Documentation/devicetree/bindings/input/adafruit%2Cseesaw-gamepad.yaml).
* Switch jacks: [Adafruit, DIY adaptive game controllers](https://learn.adafruit.com/diy-adaptive-game-controllers?view=all); [Origin Instruments Swifty](https://www.orin.com/access/swifty); [Lancaster University paper](https://eprints.lancs.ac.uk/id/eprint/224120).
* XAC: [Xbox Adaptive Controller](https://www.xbox.com/en-US/accessories/controllers/xbox-adaptive-controller); [Wikipedia](https://www.wikipedia.org/wiki/Xbox_Adaptive_Controller).
* W3C Gamepad: [W3C Gamepad, Working Draft of 19 November 2026](https://www.w3.org/TR/2026/WD-gamepad-20261119/).
* ISO/IEC 13066-1: [catalogue entry](https://standards.iteh.ai/catalog/standards/iso/4ee5b352-8e61-4dee-b1e5-b9ce58dab73e/iso-iec-13066-1-2011).
* Makers Making Change: [OpenAT Joysticks announcement (Neil Squire)](https://www.neilsquire.ca/openat-joysticks-to-increase-digital-access-for-canadians-with-disabilities/); [Oak Compact Joystick](https://www.github.com/makersmakingchange/Oak-Compact-Joystick); [Forest Joystick Mouse Hub](https://www.github.com/makersmakingchange/Forest-Joystick-Mouse-Hub); [LipSync Wireless](https://github.com/makersmakingchange/LipSync-Wireless).
* Badgeware: [badgeware-docs: guides/buttons.md, api/badge.md, tutorials/creating_a_game_part_1.md](https://github.com/pimoroni/badgeware-docs); [tufty2350: modules/common/qwstpad.py](https://github.com/pimoroni/tufty2350/blob/main/modules/common/qwstpad.py).

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-20 | Reviewed by the author and frozen as the survey of Dec 4, 2026, with a note on what came later. Row 2 marked superseded by HID-BASIS open point 26. Row 5: the W3C button numbers checked against the Working Draft of 19 November 2026, and the link updated. Unchecked items tagged | The author's rulings in the review |
| 2026-12-20 | Row 6: the mention of MSPM0_Seesaw removed | The author: the MSPM0 is retired |
| 2026-12-04 | First survey, with the Badgeware report | Issue 1 |

A review may or may not have been sufficient. Parts that may require further review are
marked where they stand.
