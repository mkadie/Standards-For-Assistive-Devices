> **Reviewed by the author on 2026-12-20** ([Revision history](#revision-history)). A review may or may not have been sufficient.

# The common mapping — draft 0.2

*What each input **means**, and how it is written on every interface. Part of
the [Assistive Device Communication Standards for Interoperability](../README.md). Licence: CC BY-SA 4.0
([LICENSE.md](../LICENSE.md)). The codes checked against their primary sources on Dec 20, 2026 are named in the
Revision history; what is still unchecked is marked *(may require further review)*.*

**Companion documents:**

* [INTERFACES.md](INTERFACES.md) says **how** devices connect: USB, switch jacks, XAC,
  I2C and others.
* This document says **what** travels over each of them. Every interface uses the same
  meanings.

## 1. Principles

1. **USB HID is the baseline.** Every input has one canonical identity: its **USB HID
   usage** (usage page and usage ID), from the HID Usage Tables published by the USB-IF.
   USB HID is supported by nearly every computer, tablet, phone and console adapter. Most
   assistive devices already speak it, and those that don't usually send something that
   maps onto keyboard or HID events. Every other interface is listed **against** the HID
   usage, so converting between any two interfaces goes through one table.
   *We use the usage numbers (facts) and link the USB-IF documents; we do not copy them.
   See [../docs/ip-notes.md](../docs/ip-notes.md).*
2. **Meaning first.** The common core is eight **standard actions**:
   * UP, DOWN, LEFT, RIGHT;
   * SELECT, BACK, HOME, AUX.

   A device turns the user's body (sip, puff, a head turn, a joystick, a switch) into
   actions. A host turns actions into its own controls. Neither needs to know about the
   other.
3. **Gamepad buttons are named by position**: south, east, west, north. This follows the
   Linux kernel and SDL3, because brand letters disagree. Nintendo's "A" is on the east,
   Xbox's on the south.
4. **Every mapping is included, even for closed systems.** Where an interface is
   restricted, its mapping is still listed for reference, because a person or an adapter
   may need it:
   * licensed console protocols;
   * platform APIs.

   Implementing the restricted protocol itself is a separate matter (INTERFACES.md §8).
5. **One input, many equivalents.** A host that receives *any* listed equivalent of an
   action SHOULD treat it as that action. A device that sends over USB uses the keyboard
   usage by default, because it is accepted most widely.    It MAY be configured to send the
   consumer, desktop or gamepad equivalent instead.
6. **The user's configuration wins.** *(author, Dec 20)* A user may need keys remapped,
   and a remapping the user has made stays in force across all of that user's devices.
   Within what the user has set, the mappings and defaults of this standard apply. How a
   remapping travels from one device or host to the next is open (§7).

## 2. The standard actions — canonical HID usages

| # | action | meaning | **canonical: Keyboard page 0x07** | Consumer page 0x0C (menu) | Generic Desktop 0x01 | gamepad (Button page 0x09) |
|---|---|---|---|---|---|---|
| 0 | **UP** | move / scroll up, previous line | `0x52` Up Arrow | `0x42` Menu Up | `0x90` D-pad Up | d-pad up |
| 1 | **DOWN** | move / scroll down, next line | `0x51` Down Arrow | `0x43` Menu Down | `0x91` D-pad Down | d-pad down |
| 2 | **LEFT** | move left, previous | `0x50` Left Arrow | `0x44` Menu Left | `0x93` D-pad Left | d-pad left |
| 3 | **RIGHT** | move right, next | `0x4F` Right Arrow | `0x45` Menu Right | `0x92` D-pad Right | d-pad right |
| 4 | **SELECT** | activate, confirm, fire, jump | `0x28` Enter (alternative: `0x2C` Space) | `0x41` Menu Pick | `0x89` System Menu Select | **south** face |
| 5 | **BACK** | cancel, close, go up a level | `0x29` Escape | `0x46` Menu Escape; `0x224` AC Back | `0x88` System Menu Exit | **east** face |
| 6 | **HOME** | leave to the launcher / main menu | `0x4A` Home | `0x223` AC Home | `0x85` System Main Menu | centre / guide |
| 7 | **AUX** | second action, pause, toggle | `0x2B` Tab | — | `0x84` System Context Menu | **west** face |

The `#` column is the bit number in the OIR I2C report (OIR-I2C.md §4). The Consumer page
and Generic Desktop codes in this table were checked against HUT 1.7 on Dec 20, 2026.

**Direction conventions**, the same on every interface:

* RIGHT is +X and DOWN is +Y, in screen coordinates.
* For a head pointer: turning to the user's right is RIGHT, and tilting the chin down is
  DOWN.
* For a joystick: pushing it away from the user is UP.
* Directions are 4-way unless the user chooses diagonals.

**Confirm / cancel.** SELECT = south and BACK = east by default, as on Xbox, Android
and current PlayStation. Some regions and older consoles confirm with east *(may require
further review)*. A
**host** MAY swap them; a device never does, because it reports meaning.

## 3. Pointer and typed keys

| input | canonical HID usage | notes |
|---|---|---|
| pointer X / Y | Generic Desktop `0x30` X, `0x31` Y | absolute or relative; +X right, +Y down. Gamepad: left stick |
| wheel | Generic Desktop `0x38` Wheel | |
| slider / dial | Generic Desktop `0x36` Slider, `0x37` Dial | absolute, one axis, in a joystick or gamepad collection. A device MAY also send it as pointer X, or turn it into actions (HID-BASIS.md §4, Sliders) *(draft 0.2, proposed)* |
| mouse buttons | Button page `0x01` primary, `0x02` secondary, `0x03` tertiary | primary = SELECT, secondary = BACK, tertiary = AUX |
| typed keys | Keyboard page `0x04`–`0xE7`, with the 8-bit modifier byte | exactly as in a USB boot keyboard report; text devices (chord or scanning keyboards) send these |

## 4. Crosswalk — keyboards and operating systems

| action | HID kbd | Linux evdev key | Windows virtual key | Android `KeyEvent` | Tufty / Badgeware |
|---|---|---|---|---|---|
| UP | `0x52` | `KEY_UP` 103 | `VK_UP` 0x26 | `KEYCODE_DPAD_UP` 19 | UP |
| DOWN | `0x51` | `KEY_DOWN` 108 | `VK_DOWN` 0x28 | `KEYCODE_DPAD_DOWN` 20 | DOWN |
| LEFT | `0x50` | `KEY_LEFT` 105 | `VK_LEFT` 0x25 | `KEYCODE_DPAD_LEFT` 21 | A |
| RIGHT | `0x4F` | `KEY_RIGHT` 106 | `VK_RIGHT` 0x27 | `KEYCODE_DPAD_RIGHT` 22 | C |
| SELECT | `0x28` | `KEY_ENTER` 28 | `VK_RETURN` 0x0D | `KEYCODE_ENTER` 66 (or `DPAD_CENTER` 23) | B |
| BACK | `0x29` | `KEY_ESC` 1 | `VK_ESCAPE` 0x1B | `KEYCODE_BACK` 4 (or `ESCAPE` 111) | — (host's choice) |
| HOME | `0x4A` | `KEY_HOME` 102 | `VK_HOME` 0x24 | `KEYCODE_HOME` 3 (system) / `MOVE_HOME` 122 | HOME |
| AUX | `0x2B` | `KEY_TAB` 15 | `VK_TAB` 0x09 | `KEYCODE_TAB` 61 | — (host's choice) |

Platform switch access (Android Switch Access, Apple Switch Control) lets the user
assign keyboard keys or switch-interface buttons to scanning actions. Their default key assignments are not listed here *(may require further review)*. A device that sends the HID keyboard usages above can be assigned there
without any special support.

## 5. Crosswalk — gamepads, switches and consoles

The open interfaces come first. The **restricted** ones are listed for reference (§1.4).

| action | position | HID gamepad | Linux evdev | W3C standard gamepad | SDL3 | Android | XInput | **XAC jack** | Xbox label | PlayStation label | Nintendo label |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UP | d-pad up | GD `0x90` or hat | `BTN_DPAD_UP` 0x220 | 12 | `DPAD_UP` | `DPAD_UP` 19 | `DPAD_UP` 0x0001 | D-pad up | ↑ | ↑ | ↑ |
| DOWN | d-pad down | GD `0x91` or hat | `BTN_DPAD_DOWN` 0x221 | 13 | `DPAD_DOWN` | `DPAD_DOWN` 20 | `DPAD_DOWN` 0x0002 | D-pad down | ↓ | ↓ | ↓ |
| LEFT | d-pad left | GD `0x93` or hat | `BTN_DPAD_LEFT` 0x222 | 14 | `DPAD_LEFT` | `DPAD_LEFT` 21 | `DPAD_LEFT` 0x0004 | D-pad left | ← | ← | ← |
| RIGHT | d-pad right | GD `0x92` or hat | `BTN_DPAD_RIGHT` 0x223 | 15 | `DPAD_RIGHT` | `DPAD_RIGHT` 22 | `DPAD_RIGHT` 0x0008 | D-pad right | → | → | → |
| SELECT | **south** | Button 1 | `BTN_SOUTH` 0x130 | 0 | `SOUTH` | `BUTTON_A` 96 | `A` 0x1000 | A | A | Cross | B |
| BACK | **east** | Button 2 | `BTN_EAST` 0x131 | 1 | `EAST` | `BUTTON_B` 97 | `B` 0x2000 | B | B | Circle | A |
| AUX | **west** | Button 3 | `BTN_WEST` 0x134 | 2 | `WEST` | `BUTTON_X` 99 | `X` 0x4000 | X | X | Square | Y |
| HOME | centre / guide | *(varies; may require further review)* | `BTN_MODE` 0x13c | 16 | `GUIDE` | `BUTTON_MODE` 110 | — (not exposed by XInput) | — | guide | PS | Home |
| *(spare)* | **north** | Button 4 | `BTN_NORTH` 0x133 | 3 | `NORTH` | `BUTTON_Y` 100 | `Y` 0x8000 | Y | Y | Triangle | X |

The W3C numbers were checked on Dec 20, 2026 against the Working Draft of 19 November 2026.

**Linux and Xbox pads** *(added Dec 20, 2026)*. The evdev names above are by position, as
the kernel's gamepad specification defines them. The kernel's Xbox driver does not follow
it: `BTN_X` is defined as `BTN_NORTH` and `BTN_Y` as `BTN_WEST` (`input-event-codes.h`),
and the driver reports the Xbox X button, which sits on the west, as `BTN_X` (`xpad.c`). A
host that trusts the position names would swap AUX and the spare button on a real Xbox
pad. The kernel's specification says that legacy drivers often do not comply and that user
space has to correct them; a Linux host SHOULD use SDL's mapping, which does. *(Checked
for the Xbox 360 handler; other pads may require further review.)*

**Pointer** = the left stick: Linux `ABS_X` / `ABS_Y`, W3C axes 0 / 1, XInput `sThumbLX`
/ `sThumbLY`. The XAC thumbstick comes from its USB ports.

**More gamepad controls** (shoulders, triggers, start, view / select, stick clicks) are
not standard actions. They keep their positional names (`BTN_TL`, `BTN_TR`, `BTN_START`,
`BTN_SELECT`, …) and MAY be offered as an extension later.

**3.5 mm switches.** A switch carries **one action**, chosen in the device or host
configuration. Recommended defaults:

* one-switch setup: switch 1 = SELECT;
* two-switch setup: switch 1 = SELECT, switch 2 = BACK. For scanning, switch 2 = RIGHT
  (next) instead.

**Real controllers on a host.** The community SDL GameControllerDB (zlib licence, *may require
further review*) maps hundreds of USB gamepads onto SDL's positional layout. A host
can use it to read an arbitrary gamepad as standard actions. Reference it; do not copy
it.

### 5.1 Badgeware hosts (Tufty 2350, Badger, Blinky)

Badgeware gives its buttons no fixed meanings. The common convention (the launcher and the
snake example; `capkit` follows it) and the Qw/ST Pad give this mapping. Source:
[../docs/related-standards.md](../docs/related-standards.md), "Badgeware".

| action | badge button | Qw/ST Pad |
|---|---|---|
| UP | `BUTTON_UP` | U |
| DOWN | `BUTTON_DOWN` | D |
| LEFT | `BUTTON_A` | L |
| RIGHT | `BUTTON_C` | R |
| SELECT | `BUTTON_B` | the south button *(which letter: may require further review)* |
| BACK | — *(open; issue #5)* | − *(proposed)* |
| HOME | `BUTTON_HOME` (resets to the launcher) | + *(proposed)* |
| AUX | — *(open; issue #5)* | the west button *(may require further review)* |

## 6. Default mappings for common device shapes *(proposed Dec 20; for discussion)*

**Our goal** is to give the user as much power as possible, with as little frustration
and as little outside help as possible ([../README.md](../README.md), Goal). Default
mappings serve the first victory layer and our aim that no configuration is required for
interoperability. Proposed,
for discussion: each common device shape has a default mapping, so that a device and a
host can each assume what the other does, with no configuration on either side. These
rows are first stones to start the discussion; nothing here is decided.

| device shape | control | proposed default | Keyboard page 0x07 |
|---|---|---|---|
| D-pad-like device | first D-pad | Up, Down, Left, Right arrow keys | `0x52`, `0x51`, `0x50`, `0x4F` |
| D-pad-like device | second D-pad | W, A, S, D (up, left, down, right) | `0x1A`, `0x04`, `0x16`, `0x07` |
| D-pad-like device | first two buttons | Space, Enter | `0x2C`, `0x28` |
| D-pad-like device | further buttons | to settle: probably the number keys, starting with 1. Past two buttons the device has gone beyond the familiar gamepad | `0x1E` (1) upward |
| general button array (3×2 or 4×2, three or four across and two down, as on our AAC devices) | each button | the number keys in order, starting with 1, across each row with the top row first: 1 2 3 over 4 5 6, or 1 2 3 4 over 5 6 7 8 *(author, Dec 20)* | `0x1E` (1) to `0x26` (9); `0x27` (0) as a possible tenth key |
| general button array | past a certain count | it is probably a keyboard; the count is to settle | |
| fixed-mapping button array (a needs board) | each button | the device identifies as a keyboard and sends the text that belongs to the button | typed keys (§3) |

To settle:

* **Space, Enter and the eight actions.** §2 gives SELECT as Enter, with Space as its
  alternative, and BACK as Escape. The first two buttons above are Space and Enter. How
  the two fit together is open for discussion. It is a perfect example of why a written
  standard, open to as much feedback as possible, is good.
* **Numbered from 1.** The buttons present as number keys, and the first is 1, not 0 as
  some might have it. 0 may be the tenth key in a ten-key layout. The alternative,
  Button page (0x09) buttons, has no limit, but a desktop does nothing with them until
  software listens. Open for discussion.
* **Row and column names.** {1,1}, {1,2} … {3,2} describe the device itself best and are
  the least useful in general, so they are not proposed.
* **Key lists.** Under HID-BASIS.md §8 point 27, a D-pad device or a button array lists
  its few keys, and a needs board that types text is a full keyboard.
* **Keyboard layout.** A needs board types its text as key positions, so the text
  depends on the host's keyboard layout (HID-BASIS.md §4).
* **A needs board that changes with its context.** On its own a needs board has a
  simple function: it says "I am thirsty", "hungry" or "tired". Plugged into another
  device, such as a game console, wouldn't it be nice if it worked as a game controller
  automatically? There are issues. The user must still be able to break out of the game
  to communicate a need or an emergency. One idea: if any key is held for 5 seconds or
  more, the device "disconnects" and reverts to its default needs-board function. A
  friendly example: a user is playing Ms. Pac-Man and gets thirsty, holds a button, uses
  the board to ask for water, and then holds it again to resume the game. There is a lot
  to think about and discuss here, and the design is not settled. A first example *(author, Dec 20)*:
  five buttons in a plus, Thirsty, Hungry, Tired, Yes and No. On its own each button speaks
  its phrase: "I am thirsty", "I am hungry", "I am tired", "Yes, please" and "No, thank
  you". Plugged into a game, the middle button is SELECT and each of the others is its
  direction. It would be a
  second configuration of the device (HID-BASIS.md §1 rule 9).
* **The hold time.** The 5 seconds above is a starting number *(author, Dec 20)*. It began as
  30 seconds, pulled out of the air, which was probably too long for an emergency,
  especially for someone with limited strength. One key that always breaks out at once may
  be better.
  Whatever the default is, the user should be able to configure it.

## 7. Open points

* Check what is still marked *(may require further review)*. The HUT 1.7 and W3C codes
  were checked on Dec 20, 2026 (Revision history).
* A device's default USB output for actions is keyboard (principle 5). Whether a device
  class should default to something else (a joystick to gamepad), and how a device and a
  host agree on a presentation, are HID-BASIS.md §8 points 28 and 29.
* How a user's remapping stays in force across devices (principle 6): where it is stored,
  and how it reaches a new device or host.
* Decide BACK and AUX for hosts without those buttons (the Tufty; issues #5 and #8)
  *(may require further review)*.

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-20 | The name of the standards is now "Assistive Device Communication Standards for Interoperability" (was "Assistive Device Communication Standards") | The author, Dec 20 |
| 2026-12-20 | Reviewed by the author. Draft number 0.2. Principle 6 added: the user's configuration wins, and a remapping stays in force across the user's devices. Codes checked against primary sources: Consumer page 0x40 to 0x46, 0x223 and 0x224, and Generic Desktop 0x84, 0x85, 0x88, 0x89 and 0x90 to 0x93, against HUT 1.7; the W3C button numbers against the Working Draft of 19 November 2026. A warning added on Linux and Xbox pads, from the kernel's `input-event-codes.h` and `xpad.c`. The default USB output stays keyboard; the open point now points to HID-BASIS points 28 and 29. Five unchecked items tagged | The author's rulings in the review |
| 2026-12-20 | Section 6, default mappings for common device shapes: proposed, with the numbering order, the 5-second hold and a first example needs board | The author's proposal and rulings of Dec 20 |

A review may or may not have been sufficient. Parts that may require further review are
marked where they stand.
