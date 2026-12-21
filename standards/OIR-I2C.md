> **Reviewed by the author on 2026-12-20** ([Revision history](#revision-history)). A review may or may not have been sufficient.

# Open Input Report (OIR) over I2C — draft 0.2

*Part of the [Assistive Device Communication Standards for Interoperability](../README.md). Status: **draft 0.2, reviewed by the author on 2026-12-20**. Version 2 is not yet implemented; version 1 runs on the
Sip-N-Puff cap and the Tufty badge (§10). Started 2026-12-04 in Badgeware_Tufty; lives here since.
Licence: CC BY-SA 4.0 ([LICENSE.md](../LICENSE.md)).*

## 1. Purpose

OIR lets an **assistive input device** drive any **host** that has an I2C port, with
the least possible integration work on both sides. Examples:

* assistive input devices: a sip-and-puff, a switch box, a head pointer, a chord
  keyboard;
* hosts: a badge, a microcontroller board, a game, a toy.

It does for I2C what USB HID does for USB, but it is small enough to implement in an
afternoon:

* **One plain read.** The host reads 8 bytes from one address. There are no registers
  to set up, no descriptors to parse, and no interrupt line needed (a device also offers
  one, which spares the host from polling; [HID-BASIS.md](HID-BASIS.md) §6).
* **Meaning, not mechanics.** The device reports what the user *means*: UP, DOWN,
  LEFT, RIGHT, SELECT, BACK, HOME, AUX. It does not report what the user's body did
  (sip, puff, head turn). The device does its own mapping, so a host written once
  works with every OIR device.
* **Keyboard equivalence.** Each action is defined by its USB HID usage, and that
  defines its key: arrows, Enter, Escape, Home, Tab (see [MAPPING.md](MAPPING.md)).
  Devices that type send standard USB HID key codes. So any UI that a keyboard can drive
  can be driven by OIR.
* **One family.** OIR is the I2C member of a set of interfaces that all carry the same
  mapping ([INTERFACES.md](INTERFACES.md)).

The key words MUST, SHOULD and MAY are used as in RFC 2119.

## 2. Roles and levels

* **Device:** the I2C *target* (the assistive input).
* **Host:** the I2C *controller* (the thing being controlled).

| level | name | the device provides | example |
|---|---|---|---|
| 1 | **Actions** | the 8 standard actions (§5) | a 2-switch box, sip-and-puff |
| 2 | **Pointer** | Level 1 + X/Y (§6) | head pointer, joystick |
| 3 | **Keys** | Level 1 + typed keys (§7) | chord / scanning keyboard |

Every device MUST serve the 8-byte core report (§4). A host that only understands
Level 1 works with every device.

Levels say what a device sends. Tiers ([HID-BASIS.md](HID-BASIS.md) §2) say how much a
host can learn. They are different scales *(added Dec 20)*.

## 3. Electrical and bus

* **Connector.** The device SHOULD use Qwiic / STEMMA QT / Qw/ST: 4-pin JST-SH,
  pins GND, 3V3, SDA, SCL. *Draft 0.2 (author, Dec 19):* it SHOULD also carry a 5-pin
  JST-SH connector, keyed, in the Arduino ESLOV pin order at 3.3 V (3V3, INT, SCL, SDA,
  GND; *author, Dec 20*), and drive the INT
  pin whenever it has new input. The 5-pin connector is optional but encouraged, proposed
  for full or future compliance: a Qwiic-only device complies, and a host MAY ignore INT
  and poll over Qwiic ([HID-BASIS.md](HID-BASIS.md) §6).
* **Logic and pull-ups.** Logic is 3.3 V. *Proposed (author, Dec 19):* a compliant device
  MUST use 3.3 V logic and SHOULD be 5 V tolerant, for example with the AN10441 MOSFET
  level shifter ([HID-BASIS.md](HID-BASIS.md) §6). *Changed in draft 0.2 (Dec 11 review):* every
  device installs its pull-ups as-is, as Qwiic and STEMMA QT boards do (typically
  10 kΩ), on a cut jumper or solder bridge so they are easy to remove. At 3.3 V the
  combined pull-up must stay above about 970 Ω, so ten 10 kΩ boards on one bus is the
  limit. Long cables may need a stronger pull-up at the host.
* **Speed.** The device MUST work at 100 kHz and MAY support 400 kHz. Hosts SHOULD use
  100 kHz with long cables, for example from a head-worn device.
* **Power.** A device powered from the connector's 3V3 MUST state its maximum current.
  A device with its own supply (USB, battery) MUST NOT drive the connector's 3V3 pin:
  leave it open, or feed it in through a diode. *Lesson learned: a Pico's regulator and
  a badge's supply must never meet.*
* **Unpowered device.** It must not hold the bus down. Hosts MUST use a bus timeout and
  carry on without the device.
* **Address.** The default is **0x64** *(decided 2026-12-04)*, with **0x65–0x67** selectable on
  the device, so up to four OIR devices share one bus. Any other legal address can be
  stored by command. The device shows its address at power-up. Hosts look at all four.
  The rules and the survey behind the choice are in [I2C-ADDRESSES.md](I2C-ADDRESSES.md).
  *(The first draft used 0x42–0x45, which clashes with u-blox GNSS and with SHT4x
  humidity sensors at 0x44. 0x42 stays only for the version 1 report, §10.)*

## 4. The core report (8 bytes, every device)

The host performs a plain read of 8 bytes from the device address, with no write
first.

| byte | content |
|---|---|
| 0 | high nibble: report version **2**. Low nibble: **counter**, +1 for every completed read |
| 1 | actions **held** now (bitmask, §5; meanings in MAPPING.md) |
| 2 | actions **pressed** since the last completed read (latched, §5) |
| 3–4 | **X**, int16 little-endian (§6); 0 when there is no pointer |
| 5–6 | **Y**, int16 little-endian (§6); 0 when there is no pointer |
| 7 | flags (below) |

Flags (byte 7):

| bit | meaning |
|---|---|
| 0 | X/Y valid this report |
| 1 | device fault (sensor missing or failed); actions may still work |
| 2 | X/Y are relative (deltas since the last read), not absolute |
| 3 | keys waiting: read 16 bytes to get them (§7) |
| 4 | the device is in a calibration / menu mode: ignore its actions |
| 5 | HID input reports waiting: read them with `G` (draft 0.2; `G` is under review, HID-BASIS.md §8 point 26) |
| 6 | output busy: a text terminal is still changing its cells after the last write (draft 0.2) |
| 7 | reserved, sent as 0 |

**Rules.**

* **Latching.** A press MUST stay set in byte 2 until a read that includes byte 2
  completes. A read cut short before byte 2 leaves the latches in place. Two presses of
  the same action between two reads collapse into one. That is why hosts poll at
  20 Hz or more.
* **Held.** Byte 1 MUST reflect the current state at the time the read starts.
* **Liveness.** If the counter is unchanged for 25 polls, the host treats the device
  as frozen. A device that NACKs is absent. In either case the host SHOULD fall back to
  its own controls and retry about once a second.
* **Answer at once.** The device MUST have the report ready before the host asks for
  it, and SHOULD NOT clock-stretch for more than 1 ms. *Lesson learned: a device that
  stretched 5–15 ms per read cut a game from about 40 to about 22 fps.*

*The polling rate, the 25-poll rule and the hysteresis defaults of §5 are design numbers,
and the bench figure above is from the author's notes and has not been repeated; all may
require further review.*

## 5. The standard actions in the report

Bytes 1 and 2 carry the eight standard actions, one bit each. **What each action means,
and its equivalent on every other interface (USB HID keys, gamepads, switch jacks, the
XAC, operating-system key codes), is defined once, in [MAPPING.md](MAPPING.md) §2.** This
document only fixes the bits:

| bit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| action | UP | DOWN | LEFT | RIGHT | SELECT | BACK | HOME | AUX |

* Directions follow MAPPING.md §2: RIGHT = +X, DOWN = +Y; 4-way unless the user chooses
  diagonals.
* **The device turns a pointer into directions** itself, with hysteresis, so that
  Level 1 hosts get directions with no extra work. Recommended defaults: on past 12° (or
  40 % of full scale), off below 7°. A host MAY instead derive its own directions from
  X/Y (§6) and ignore bits 0–3.
* **A one-axis device (slider or dial) turns its position into actions** the same way:
  zones with hysteresis step UP and DOWN (or LEFT and RIGHT), and its commit (dwell,
  release, end stop or a switch on its input jack) is SELECT (HID-BASIS.md §4, Sliders;
  *draft 0.2*).
* **How the device maps the user's body to actions is the device's business**, and SHOULD
  be configurable on the device. The Sip-N-Puff's proposed defaults are in its
  `docs/STANDARDS.md`.

## 6. Pointer (Level 2)

* **Absolute** (flag 2 clear): X and Y run from −32767 to +32767 across the device's
  full range. For a head pointer, ±32767 = ±range degrees around the zero pose; the
  range is given in the info block (§8). Values beyond the range are clamped.
* **Relative** (flag 2 set): X and Y are counts since the last completed read, like a
  mouse. They are cleared when byte 6 has been read.
* The signs follow §5: +X is right, +Y is down.
* A one-axis device (slider or dial) reports on X, absolute, with Y = 0 (*draft 0.2*).
* Flag 0 is set only when this report carries a fresh sample.

## 7. Keys (Level 3) — typed text

A device that types (a chord keyboard, a scanning keyboard) sets flag 3 when keys are
waiting. The host then reads **16 bytes**: the 8-byte core, then this block.

| byte | content |
|---|---|
| 8 | low nibble: number of key events in this report (0–3). Bit 7: keys were lost (the queue overflowed) |
| 9 | HID modifier byte for the events below (bit 0 LCtrl, 1 LShift, 2 LAlt, 3 LGUI, 4–7 right-hand modifiers), exactly as in a USB keyboard report |
| 10–12 | up to 3 key **press** events, HID usage IDs (page 0x07), oldest first; 0 = none |
| 13 | device-specific held bits (for example raw sip / puff), for diagnostics only |
| 14 | device-specific pressed bits (latched), for diagnostics only |
| 15 | CRC-8 (polynomial 0x07, initial value 0) over bytes 0–14 |

* Key events MUST stay queued until a 16-byte read completes, so none are lost between
  polls.
* A device that has nothing to type still answers a 16-byte read. Byte 8 is then 0,
  which gives hosts the diagnostics and the CRC.
* **Why HID usage IDs:** a device that already has a USB keyboard mode can reuse its
  own tables. A host can pass the codes straight to a USB keyboard stack, or map them
  to characters with any standard US layout table.

## 8. Commands and the info block (optional for the host)

The host MAY write a command: one byte, followed by the arguments listed for `A`, `D`, `H`, `G` and `O`. The device MUST ignore commands it does not know.

*Under review (author, Dec 19):* `H`, `G` and `O` carry HID descriptors and reports in our own framing. It is proposed to use Microsoft's HID over I2C 1.0 for that job instead and to withdraw these three commands ([HID-BASIS.md](HID-BASIS.md) §8, open point 26). The core report and the other commands are not affected.

| byte | effect |
|---|---|
| `I` 0x49 | the next read returns the **info block** below instead of the report |
| `R` 0x52 | recentre the pointer: the current pose becomes 0, 0 |
| `C` 0x43 | clear latched presses and queued keys (for example when the host changes screens) |
| `Z` 0x5A | device-specific re-zero / calibrate |
| `A` 0x41 | set the device's I2C address (6 bytes, with an unlock key and a CRC; [I2C-ADDRESSES.md](I2C-ADDRESSES.md) §5) |
| `D` 0x44 | followed by an offset byte: the next read returns up to 32 bytes of the **full description** from that offset ([DESCRIPTOR.md](DESCRIPTOR.md) §2.2, §5) |
| `U` 0x55 | a device SHOULD answer it *(author, Dec 20; was reserved and optional)*: the next read returns the 8-byte unique ID, the same value as DESCRIPTOR.md record 0x0A ([I2C-ADDRESSES.md](I2C-ADDRESSES.md) §6) |
| `H` 0x48 | followed by a 2-byte offset (little-endian): the next read returns up to 32 bytes of the device's **HID report descriptor** from that offset, then a CRC-8 seeded with `H` ([HID-BASIS.md](HID-BASIS.md)) *(draft 0.2; under review, HID-BASIS.md §8 open point 26)* |
| `G` 0x47 | followed by a report ID: the next read returns that HID input report, then a CRC-8 seeded with `G`. Presses stay latched until read (HID-BASIS.md §8, open point 2) *(draft 0.2; under review, HID-BASIS.md §8 open point 26)* |
| `O` 0x4F | followed by a report ID and the report bytes: writes a HID output report (for example braille cells or LEDs) *(draft 0.2; under review, HID-BASIS.md §8 open point 26)* |
| `T` 0x54 | *(optional)* followed by a start cell, a length and UTF-8 text: a text terminal that translates text itself writes it (DESCRIPTOR.md record 0x0E flags bit 0; HID-BASIS.md §4) *(draft 0.2)* |

**Info block** (16 bytes, read once after `I`). This is the **core description** of [DESCRIPTOR.md](DESCRIPTOR.md): a host can match any device from it alone (DESCRIPTOR.md §4).

| byte | content |
|---|---|
| 0–2 | `O` `I` `R` |
| 3, 4 | spec major, minor |
| 5 | levels: bit 0 Actions, bit 1 Pointer, bit 2 Keys; bit 3 has a HID descriptor (`H`, `G`, `O`; draft 0.2, under review); bit 4 text output (a text terminal; draft 0.2) |
| 6 | the actions this device can produce (bitmask, §5) |
| 7 | pointer range in degrees (head pointer), or 0 |
| 8 | maximum current from the connector's 3V3, in units of 2 mA (0 = self-powered) |
| 9 | address source: bits 0–1 = 0 default, 1 hardware, 2 stored by command, 3 automatic ([I2C-ADDRESSES.md](I2C-ADDRESSES.md) §5.3) |
| 10–15 | short device name, ASCII, padded with 0 (for example `SNPUFF`) |

## 9. What a host has to do (the whole integration)

```python
r = i2c.readfrom(0x64, 8)                 # 1. one plain read, 20-100 Hz, bus timeout set
if r[0] >> 4 == 2:                        # 2. an OIR report
    for bit, button in ACTION_TO_MY_BUTTON:   # 3. map the 8 actions once (§5 table)
        if r[2] & (1 << bit): press(button)
        set_held(button, r[1] & (1 << bit))
```

**Finding devices** *(proposed, author Dec 19)*. A host scans the block 0x64–0x67, reads
the info block (§8) of every device that answers, and SHOULD scan again on every wake from
sleep and whenever a device stops answering ([HID-BASIS.md](HID-BASIS.md) §6, open point
19).

The host SHOULD merge OIR actions into its own controls **in firmware or the
operating system**, below the apps. Then every app, including ones written later,
works with every OIR device. On the Tufty today, this layer is
`badge_apps/lib/capkit.py` in the Badgeware_Tufty repository, in user space.

The host layer SHOULD give apps the **same queries the host's own buttons have**, per
action and per frame. On Badgeware these are `pressed`, `released`, `held` and
`changed`; byte 2 gives "pressed", byte 1 gives "held", and the other two follow from
held across frames. Apps then need no new API: an OIR action looks exactly like a
built-in button. (Taken from the Badgeware docs; see
[../docs/related-standards.md](../docs/related-standards.md), "Badgeware".)

## 10. Compatibility with the current Sip-N-Puff report (version 1)

Today's cap serves a version 1 report at 0x42. It is the same 8-byte shape, but bytes 1 and 2
are device bits (bit 0 SIP, bit 1 PUFF, then double / hold), and it clock-stretches.

* Hosts SHOULD accept version 1 and map SIP → SELECT and PUFF → SELECT, as `capkit`
  and the game do now.
* Moving the cap to version 2 is a firmware option (`i2c_target_protocol = 1 | 2`). It
  changes the contract in both repositories at once.

## 11. Open decisions (author)

1. **Name and number.** Decided 2026-12-04: the family was named the Open Input
   Electronic Signaling Standards (chosen over "… Electronic Communication Standards").
   *Changed 2026-12-20 (author):* the lead name is **Assistive Device Communication
   Standards**, the name the paper uses. "Open Input Report" stays the name of this I2C
   wire format inside the family. The draft number is 0.2.
2. **Publishing and licence.** Decided:
   * this repository, private at first. It was made public on 2026-12-20; the merges of
     the repositories that adopt it follow the author's review;
   * the text under **CC BY-SA 4.0**.

   Decided later the same day: the contributor patent pledge. *Changed 2026-12-19: no
   patent pledge is made in this draft ([PATENTS.md](../PATENTS.md)).*
   Code: **MPL-2.0** ([LICENSE.md](../LICENSE.md)).
3. **Default address.** Decided 2026-12-04: the block **0x64–0x67**, default 0x64,
   adjustable by hardware and soft-coded by command, with automatic assignment reserved
   for later ([I2C-ADDRESSES.md](I2C-ADDRESSES.md)). The command details are still draft.
4. **BACK and AUX on hosts without those buttons.** On the Tufty, should BACK be HOME,
   or nothing? *Research item, low priority (author, 2026-12-04).* Badgeware's docs give
   no answer; the Qw/ST Pad has + and − that could carry them (MAPPING.md §5.1). *Stays
   open (author, Dec 20; issue #8).*
5. **Long puff = HOME.** Should the device own this gesture (as in §5), or the host (as
   `capkit` does today)? *Research item, low priority (author, 2026-12-04). Stays open
   (author, Dec 20; issue #8).*

6. **What to adopt from existing standards.** The candidates are in
   [../docs/related-standards.md](../docs/related-standards.md), notably the Adafruit Seesaw
   gamepad profile, HID-over-I2C for hosts with an OS, and the XAC jack mapping. Gamepads:
   buttons are named by position (south / east / west / north), as Linux and SDL3 do;
   brand letters appear only in plain-text compatibility tables (now in [MAPPING.md](MAPPING.md)).

## 12. To make it real

* **Reference device library** (CircuitPython `i2ctarget`, Arduino `Wire`): a
  pre-built report, latches, info block. It should also fix the cap's clock stretching
  (§4).
* **Reference host drivers** (MicroPython, CircuitPython, Arduino): about 50 lines
  each.
* **Conformance tester:** a host script that checks each rule in §4–§8 and prints
  pass / fail. It could run on the badge or the UNO Q.
* **First devices:**
  * the Sip-N-Puff cap (Levels 1–2);
  * the [Chordasaurus](https://github.com/mkadie/Chordasaurus) keyboard (Level 3), whose
    chords become HID key events;
  * a two-switch box (Level 1).

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-20 | The name of the standards is now "Assistive Device Communication Standards for Interoperability" (was "Assistive Device Communication Standards") | The author, Dec 20 |
| 2026-12-20 | Reviewed by the author. Status line: version 2 is not yet implemented, version 1 runs on the Sip-N-Puff cap and the Tufty badge. Section 11 brought up to date (draft 0.2; the repository is public). A device SHOULD answer `U` with its unique ID (was reserved and optional). Chordasaurus named as a first device. The two research items stay open. Levels and tiers told apart. `G` and `H` marked under review where the flags name them. Design numbers and the bench figure tagged | The author's rulings in the review |
| 2026-12-20 | Section 3: the keyed 5-pin connector at 3.3 V | The author's rulings of Dec 20 |
| 2026-12-19 | Draft 0.2: the interrupt connector, 3.3 V logic, commands `H`, `G`, `O` and `T`; `H`, `G` and `O` then put under review in favour of HID over I2C | The author's review answers of Dec 19 |

A review may or may not have been sufficient. Parts that may require further review are
marked where they stand.
