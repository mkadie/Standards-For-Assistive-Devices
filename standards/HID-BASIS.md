# HID as the basis of every interface — draft 0.2

*Part of the [Assistive Device Communication Standards for Interoperability](../README.md). Status: **draft 0.2, reviewed by the author on 2026-12-20**; proposals and open points are marked where they stand. Licence: CC BY-SA 4.0
([LICENSE.md](../LICENSE.md)).*

**Reviewed by the author on 2026-12-20** ([Revision history](#revision-history)). A review may or may not have been sufficient.

**What this is.** Today MAPPING.md uses USB HID *usages* as the meaning of every input. This
goes one step further: a device's **USB HID report descriptor** becomes its main
description, and **every interface carries the same descriptor and the same report
bytes**. Our own wire formats (OIR, serial) become thin framings of HID reports, plus the
small 8-byte core report for hosts too small to parse HID.

Triggered by the braille display (author, 2026-12-15: "use the USB-IF HID Braille page
(0x41) as the basis of the other interfaces … wherever possible"). The braille display's
profile under this rule is in `open_braille_display_pcb/docs/standard_text_terminal.md`.

**Draft 0.2 and the Dec 11 review.** The author decided on 2026-12-15 that this document
supersedes the review of Dec 11 ([../docs/communication-standards-review.md](../docs/communication-standards-review.md),
draft 2). The review's decisions that add to the HID basis are carried in here (§2 to §6,
each marked *from the Dec 11 review*). The rest are listed in the review under
"Superseded by the Dec 15 HID standard", with what replaces each.

## 1. Rules

1. **Where a HID usage exists for what the device does, use it.** Invent nothing that HID
   already names. The list of HID standards that apply to our devices is in
   [../docs/device-inventory.md](../docs/device-inventory.md) §1.
2. **One descriptor per device, built from what is fitted.** A part that is absent or
   turned off is absent from the descriptor, not present and silent.
3. **Black box.** The descriptor describes effects (actions, pointer, keys, cells,
   positions), never mechanisms (sensors, encoders, coils, segments). Mechanism detail is
   optional, in the description records (DESCRIPTOR.md §2.2), and no host may depend on it.
4. **Same bytes on every interface:**

   | interface | framing of the HID reports | ours or existing | status |
   |---|---|---|---|
   | USB | USB HID | existing | adopted |
   | Bluetooth | HID over GATT (BLE), or classic HID | existing | when a device goes wireless |
   | I2C, HID descriptors and reports | HID over I2C 1.0 (Microsoft; Linux `i2c-hid`); needs an interrupt line, so the 5-pin connector (§6). *Proposed Dec 19 as the one way to carry HID data on I2C (open point 26)* | existing | proposed |
   | I2C, small host | OIR: the 8-byte core report, by polling. `H`, `G` and `O` (descriptor and reports in our own framing) are **under review**: proposed to be withdrawn in favor of HID over I2C (open point 26) | ours | draft 0.2; `H`, `G`, `O` under review |
   | Serial (UART) | text lines: `?`, `??`, `H?`, `G <id>`, `O <id> <hex>`, unsolicited `R <id> <hex>` (§5) | ours | draft 0.2 |
   | SPI | *Open for discussion (author, Dec 20):* in principle the same ways as I2C. Earlier sketch: the OIR command set as a select transaction, then a read transaction; mode 0, 1 MHz default. HID over SPI (Microsoft, Windows 11) is the reference for OS hosts *(from the Dec 11 review)*. *See our pledge in open point 26* | ours | to define |
   | CAN | *Open for discussion (author, Dec 20):* in principle the same way as I2C. Options: **CAN XL**, whose frames carry 1 to 2,048 bytes ([CAN in Automation](https://www.can-cia.org/can-knowledge/can-xl); ISO 11898-1:2024), so a report or a whole description fits in one frame; a **start and stop** scheme over several frames; or an enhanced scheme that sends the **data length and "message x of N"**. Earlier sketch: classic CAN, HID reports and description split into 8-byte pages, 29-bit identifiers; address claim as SAE J1939-81 with the unique ID as the NAME *(from the Dec 11 review)* | ours | to define |
   | 3.5 mm, XAC | none: one switch, one action (Tier 0) | existing | adopted |

5. **The description travels as HID feature reports** on HID interfaces (vendor page,
   report IDs 0x10 core, 0x11 full, 0x12 status, proposed), and by `I` / `D` on OIR as now.
   The description records carry only what the HID descriptor cannot say (§3).
   This settles DESCRIPTOR.md §7's first open point once the vendor page is chosen.
6. **Pointer devices offer mouse or joystick.** A device with a stick or head pointer
   exposes **Mouse** (Generic Desktop 0x02) or **Joystick** (0x04), chosen by a device
   setting, and changes its descriptor (USB re-enumeration, BLE Service Changed) when the
   user changes it. *Slider work, Dec 17:* the same holds for any device whose effect is a
   position, such as a slider or a pair of sliders (§4, Sliders): it offers its axis, and a
   mouse or joystick, by the same setting.
7. **Small hosts keep working.** The OIR 8-byte core report, with the eight actions and
   the pointer, remains mandatory on I2C. A host that reads only OIR Level 1 (OIR-I2C.md §2)
   never needs HID.
8. **Devices meant for events are wired first.** Hundreds of units in one hall contend for
   the same radio spectrum, so nothing a device needs to work may depend on Wi-Fi or
   Bluetooth. USB is the primary link; BLE HID is a three-state setting, off by default
   (the rule chord_braille already follows, docs/device-inventory.md §3). *(braille display
   work, Dec 15)*
9. **Expansion by configuration** *(author, Dec 19)*. A device with more than one use
   presents the class its configuration selects: the Sip-N-Puff configured to send keyboard
   equivalents is a HID keyboard, and with its configuration file set to mouse mode it is a
   HID mouse. When a device gains a function, especially one that changes how it presents,
   the function is switched on by a configuration change, and the configuration decides how
   the device identifies itself. Until the configuration changes the device keeps its
   earlier identity, so a host that already worked with it keeps working: this is the
   standard's backward-compatibility rule. A change that alters the descriptor takes a new
   configuration ID and is signalled as in §3 (Configuration change) and rule 6. Where this
   does not make sense for a device, its variants are separate devices (separate part
   numbers in effect), each identifying itself as what it is.
10. **Configuration in human-readable text files** *(author, Dec 19)*. A device's
    configuration lives in a human-readable text file. Some devices need external software
    or an interface to reach and change it; a [CircuitPython](https://circuitpython.org/)
    device shows up as a USB drive named CIRCUITPY
    ([Adafruit](https://learn.adafruit.com/welcome-to-circuitpython/the-circuitpy-drive)) and
    reads its settings from `settings.toml`, a UTF-8 text file at the root of that drive
    ([CircuitPython documentation](https://docs.circuitpython.org/en/latest/docs/environment.html)),
    so the file opens in any text editor. The file, and an optional lock on it, are described in
    [CONFIGURATION.md](CONFIGURATION.md) *(proposed, Dec 25)*.
11. **Not for safety-critical control** *(author, Dec 19)*. By default every device under
    this standard is not for safety-critical control. The standard was first aimed at
    open-source developers and makers, who do not have the resources to build such devices
    reasonably. An extension for devices that are intended for safety-critical control is
    proposed for later: it would require every part of the chain to meet FDA or other
    regulatory requirements, and it is outside this document (open point 24).
12. **Logs are opt-in or disclosed, and human-readable** *(proposed, author Dec 19; open for
    discussion)*. Where a device keeps logs, logging that relates to how the device is
    used MUST be opt-in, or disclosed every time. Logs SHOULD be human-readable text,
    probably CSV. A device without the onboard storage for that SHOULD add an EEPROM so
    that its logs can be human-readable (open point 22).
13. **Security is optional and recommended, and never locks the user out** *(proposed, Dec 25)*.
    [SECURITY.md](SECURITY.md) gives the levels. A lock guards changes, never use, and a
    device that offers a lock MUST offer a published way to recover it with the device in
    hand.

## 2. Tiers and roles *(from the Dec 11 review)*

A host gets as much as the interface can carry, and never less than Tier 0. OIR's levels
(Actions, Pointer, Keys; OIR-I2C.md §2) say *what* a device offers inside Tier 1; the tiers
say *how much a host can learn*.

| tier | interfaces | what the host learns |
|---|---|---|
| 0: contact closure | 3.5 mm jack, digital I/O lines | nothing; the user picks the profile on the host |
| 1: standard report | USB or BLE HID keyboard, mouse, gamepad; the OIR core read on I2C | the eight standard actions, pointer, typed keys |
| 2: described | any two-way interface | the HID report descriptor, plus the description records (unique ID, configuration ID, labels, layout) |

* **Tier 0 stays silent.** No identification burst on switch lines at power-up: an XAC or
  switch interface would read it as presses. A device with both offers its closures as a
  legacy output beside a data port.
* **Three roles:** assistive device, host, tester (the conformance tester on the HIL rig).
  *Slider work, Dec 17:* the tester can also play an assistive device, sending synthetic
  input traces (tremor at 4 to 6 Hz, a jerk to full travel, drift after release) so that a
  host library's filtering and commit logic is tested the same way every time.
* **Hosts compose controls from several devices** *(slider work, Dec 17)*. A host may build
  one logical control from inputs on different devices: the axis from a slider, the click
  from a big button on a 3.5 mm jack, a rubber chicken or a Sip-N-Puff. It matches the
  parts by unique ID (§3), and when it passes input on it presents the result as one mouse
  or joystick. Operating systems already merge every mouse and switch interface this way,
  and the XAC does the same for its jacks. A device can also compose for itself by carrying
  a 3.5 mm switch **input** jack (DESCRIPTOR.md record 0x08, bit 7, proposed), so that a
  slider plus any switch is a complete pointer with no special host.
* **Hosts that pass input on.** The Talker and Chordasaurus are hosts. A phrase is a series
  of keystrokes; they can send it up to another host as a HID keyboard. Talker phrase sets
  also export as [Open Board Format](https://www.openboardformat.org/) files, a de facto
  file format, not a wire protocol: a .obf file is one board as JSON, and a .obz file is a
  zip package of one or more boards with their images and sounds *(defined Dec 20)*.

## 3. Identity and caching *(from the Dec 11 review)*

* **Unique ID, mandatory.** Every assistive device has a 64-bit unique ID (DESCRIPTOR.md
  record 0x0A, now MUST), taken from the microcontroller's unique ID. The same value is the
  USB serial-number string and the BLE Device Information serial number. Hosts tell
  devices apart by unique ID, never by product string or name. An address (I2C, CAN, USB)
  is only a mailbox that can change. It is the size of the IEEE 11073-20601 System-Id but
  not one: a System-Id must be an IEEE EUI-64, a 24-bit OUI assigned by the IEEE
  Registration Authority followed by a 40-bit maker part, and a microcontroller's unique ID
  has no OUI. A device that needs 11073 conformance carries a registered EUI-64 in this
  field instead (IEEE 11073-20601-2026, Table 3).
  *Privacy (author, Dec 19; open for discussion):* the ID is the microcontroller's own,
  unchanged. It is permanent and every host can read it, so it can be used to recognize a
  device, and through it a person, from one host to the next. Implementers and users
  should know this; a derived or resettable ID is open point 20.
* **Configuration ID.** A 16-bit ID, after the configuration pattern of IEEE 11073-20601-2026
  (our reference edition; cited, not implemented). Every ID this standard uses lies in the
  11073 *extended* range, so a device that later needs 11073 conformance keeps its ID as it
  is: **0x4000 to 0x40FF** are the standard profiles published here (one switch, two switch,
  four-way, pointer, keys); **0x4100 to 0x7FFF** are device-specific and **change whenever
  the HID descriptor or the description changes**. A device never reuses an ID for a
  different descriptor or description (11073 makes the same rule mandatory). 0x0000 is
  reserved (11073 uses it in the manager's response). This standard uses no other value:
  11073 gives 0x0001 to 0x3FFF to its 11073-104zz device specializations, 100 IDs each, and
  reserves 0x8000 to 0xFFFF. It is DESCRIPTOR.md record 0x0C.
* **Configuration change** *(from IEEE 11073-20601-2026)*. A device whose descriptor or
  description changes while in use, for example a mode switch between mouse and joystick
  (rule 6), takes the matching configuration ID and tells the host, which reads the
  descriptor again before using the new reports, as an 11073 agent releases with the reason
  configuration-changed and associates again with its new configuration ID. A host that
  cannot use the offered configuration says so and the device may offer another, as the
  11073 manager's configuration-rejected reason (new in the 2026 edition). How the signal
  travels on each transport is open point 5.
* **Caching.** A host caches each device's HID descriptor and description under its unique
  ID and configuration ID. A host that knows the pair starts at once; one that does not
  reads the descriptor and description once and keeps them.
* **What the records add to HID.** The HID descriptor gives the usages, report layout,
  logical ranges and relative or absolute axes. The records add only: unique ID,
  configuration ID, gesture labels, keyboard layout and key labels (§4), input methods,
  capability profiles, current draw, and the configuration hint.

## 4. Keyboards and braille

* **Assistive keyboards declare their layout** *(from the Dec 11 review)*. HID keyboard
  usages name key positions on a US layout, and the descriptor's country code is usually 0,
  so a host set to another layout types the wrong characters. An assistive keyboard's
  description carries its layout and key labels (record 0x0D, to define), so our hosts map
  each key by meaning. Plain HID keyboards stay Tier 1; the user picks the layout on the host.
* **Braille.** Chordasaurus and chord_braille keep their boot keyboard and may add the
  Braille page (0x41) braille-keyboard collection (dots 1–8, space) beside it
  ([../docs/device-inventory.md](../docs/device-inventory.md) §3). *From the Dec 11 review:*
  before relying on it, test a keys-only HID braille descriptor (no cells) on VoiceOver,
  and check NVDA and BRLTTY.
* **Assistive Control.** Generic Desktop 0x10, Assistive Control, is the candidate
  top-level collection for the vendor description interface, so an operating system could
  recognise an assistive device. Its definition in HUT 1.7 still has to be read *(may
  require further review)*.

### Text terminals (output devices) *(braille display work, Dec 15)*

The standard so far described input devices. A **text terminal** is a device the host writes
text or cells to: a refreshable braille display, a character display, a speech unit. It
follows the same rules: one HID descriptor, black box, optional parts absent.

* **What the host sees:** N cells it can write and a busy flag while they change; positions
  pressed (routing keys, one per cell); navigation (pan, rocker, joystick); and, if fitted, a
  pointer. Never segments, coils, drive timing or which encoder is fitted. A modular display
  may state its segment count in the description as optional detail; no host may need it.
* **Braille displays** use the Braille page (0x41): report ID 1 is the Braille Display
  collection, with the cells as one output report (8-dot cells, one byte each, bits in
  ISO/TR 11548-1 order, the same as Unicode U+2800 + byte), Router Set 1 with one Router Key
  bit per cell, and Braille Top Controls for Pan Left / Right, Rocker Up / Down / Press and
  Joystick Center / Up / Down / Left / Right. Report ID 2 is a boot-layout keyboard carrying
  the eight actions as keys; report ID 3 a mouse or 4 a joystick, by the device's pointer
  setting (rule 6), present only when a stick is fitted. Usage numbers are from Apple's
  braille HID reference, to check against the HID Usage Tables (open point 11) *(may
  require further review)*.
* **Two modes.** With a screen reader attached, the device's controls go out as Braille-page
  controls (navigation mode); otherwise as arrow keys, Enter and the mouse or joystick (input
  mode). How the device knows: Apple's screen readers write the Screen Reader Identifier
  feature (usage 0x07) on connect; NVDA and Narrator to check (open point 12) *(may require
  further review)*.
* **On OIR** a small host writes cells with `O 1 <cells>`, reads routing keys and controls
  with `G 1` (presses latched until read), and still gets the encoder and joystick as the
  eight actions and the pointer in the 8-byte core. Core flag bit 6 = output busy. Optional
  `T` (start, length, UTF-8 text) lets a device that translates text itself take text.
* **Character displays** use the Auxiliary Display page (0x14). **Speech units** have no HID
  output usage: they take serial text lines and `T` (Esp32_p4_TTS is the first).
  *Proposed (author, Dec 19):* a speech unit identifies itself as a **serial text device**.
  Over USB it is a CDC-ACM serial port that speaks each UTF-8 line it receives; on a UART
  the same text lines; on I2C the OIR `T` command. Its `?` and `??` replies and record 0x0E
  (kind 3, speech) say that it is a speech unit, so a host knows what it is talking to
  without a vendor driver. Open: the USB interface strings, and how it acknowledges
  output (started, done, failed); a possible HID route is open point 18.
* **Description:** profile bit 6 Text terminal; record 0x0E display (kind, cells, rows, dots,
  segments, cells per segment, routing keys per cell, full refresh time, flags); record 0x0F
  positions (DESCRIPTOR.md §2.2).
* **First implementation:** the modular braille display kit
  (open_braille_display_pcb, `fw/hid_descriptor.py`: about 256 bytes for 20 cells; reports
  20 bytes out, 5 in for the braille collection, 8 keyboard, 4 mouse or 5 joystick).

### Sliders and other one-axis inputs *(slider work, Dec 16 to 17)*

A slider (linear) or dial (rotary) reports a position. Some users with gross arm movement
but little finger isolation or force can move one when they cannot press a small switch.
The first one is a reprogrammed spare of the slider CAN simulator built for Jay Leno's 1914
Detroit Electric (docs/device-inventory.md).

* **Usages (rule 1).** Generic Desktop Slider (0x36) for a linear control, Dial (0x37) for a
  rotary one, inside a Joystick (0x04) or Gamepad (0x05) collection, absolute, with logical
  minimum and maximum. Two sliders used together as a pointer report X (0x30) and Y (0x31).
* **Three presentations, by device setting (rule 6):** the axis (default for a single
  slider: a mouse needs two axes); a mouse or joystick pointer, either by position
  (absolute) or by rate (a spring-centred slider whose deflection sets the speed, sent as
  relative counts); or actions only.
* **Actions for small hosts.** As a pointer device turns its stick into directions
  (OIR-I2C.md §5), a slider turns its position into actions itself: zones with hysteresis
  step UP and DOWN (or LEFT and RIGHT), and a commit (dwell in a zone, release of a
  touch-sensing knob, a push into the end stop, or a switch on its input jack) is SELECT.
  Level 1 hosts and switch-scanning menus then use it with no extra work. On the OIR core
  a single slider reports on X, absolute, with Y = 0.
* **Calibration stays on the device (rule 3).** The user's reachable range, the filter (a
  1€ filter is suggested), the rate limit for spasticity, the number of zones and the commit
  method are settings on the device, so they travel with the user from host to host. The
  host sees the calibrated result, never raw counts. Changing a setting does not change the
  descriptor, because the zones map onto the existing actions. How a host reads or writes
  such settings is open point 16.

## 5. Wire rules for our framings *(from the Dec 11 review)*

* **Little-endian** for every multi-byte integer, locked, with no flag, except messages
  sent for compliance with IEEE 11073-20601, which use its MDER encoding and so are
  big-endian *(author, Dec 19)*. Bit 0 is the least
  significant bit; bitmaps start at bit 0 of the first byte. This matches USB HID.
* **CRC-8** (polynomial 0x07, initial 0, the SMBus PEC; check value 0xF4 for `123456789`)
  on every description record stream and on every OIR or serial reply that carries a HID
  descriptor window or a report (`H`, `G`; on I2C both are under review, open point 26), seeded with the command byte the host sent, so
  a reply to the wrong command fails the check. USB and Bluetooth HID add none (the
  transport checks). On CAN the frame's own CRC stands in.
* **32-byte windows.** On OIR the descriptor, the description and long reports are read in
  windows of at most 32 bytes (the AVR Wire buffer and the SMBus block limit). The primary
  configuration fits in one window.
* **Serial lines.** `?` returns the core description, `??` the description records, `H?`
  the HID descriptor, `G <id>` an input report, `O <id> <hex>` writes an output report,
  and the device may send `R <id> <hex>` unasked. Every reply line ends with its CRC-8 in
  hex. A binary option (COBS framing) is still open.

## 6. I2C electrical

Follow Qwiic and STEMMA QT practice: every device installs its pull-ups as-is (typically
10 kΩ) on a cut jumper or solder bridge, so they are easy to remove; ten devices on one bus
is the limit. A device has its report ready before the host asks and stretches the clock
no more than 1 ms. Details in OIR-I2C.md §3. Addressing, collisions and automatic
assignment stay in I2C-ADDRESSES.md (automatic assignment deferred; one scheme shared with
CAN).

**Connectors and interrupt** *(author, Dec 19)*. An I2C device SHOULD have an interrupt
pin that it drives whenever it has new input, so a host need not poll every device on the
bus. The interrupt and its connector are **optional but encouraged**, proposed for full or
future compliance: a Qwiic-only device complies, and so does a host that only polls, such
as a Pimoroni Tufty 2350 badge. A device that has the interrupt carries two connectors on
the same bus:

| connector | pins | role |
|---|---|---|
| Qwiic / STEMMA QT, 4-pin JST-SH, 1.0 mm | 1 GND, 2 3V3, 3 SDA, 4 SCL | polling; works with every Qwiic host |
| 5-pin JST-SH, 1.0 mm (SM05B-SRSS-TB), keyed, in the Arduino ESLOV pin order | 1 3V3, 2 INT, 3 SCL, 4 SDA, 5 GND | interrupt, for hosts that use it |

The pin order is that of Arduino's ESLOV connector, from the Nicla Sense ME datasheet
(ABX00050, §6.6, J5). **The system is purely 3.3 V** *(author, Dec 20)*: pin 1 of the 5-pin
connector carries 3.3 V, where ESLOV has a 5 V rail. **The 5-pin connector must be keyed**
*(author, Dec 20)*: its 3.3 V and ground are the two end pins, so a reversed plug swaps them
and could do significant damage. On Qwiic the two sit side by side, and a reversed plug
puts them on SDA and SCL instead. **A conflict that needs discussion** *(author, Dec 20)*: on the
standard ESLOV connector pin 1 is 5 V, and here it is 3.3 V (open point 30). **Chaining I2C
connectors is encouraged** *(author, Dec 20)*: a device passes the bus on from one
connector to the next, as Qwiic boards do. Proposed with it: the 3.3 V pins of a device's
connectors are joined, so that a chain passes power through, with one host per bus
(OIR-I2C.md §3: two supplies must never meet). **I2C logic is 3.3 V** *(proposed, author Dec 19)*: a compliant device uses 3.3 V logic on
I2C, because modern parts are 3.3 V and carrying 5 V logic costs more than it is worth. A
device SHOULD be 5 V tolerant where it can be, so that a 5 V host cannot destroy it. The
two statements answer different questions: 3.3 V is what the system carries, and 5 V
tolerance is what a device survives *(author, Dec 20)*. The
cheapest generally accepted circuit is the bidirectional MOSFET level shifter of NXP / Nexperia
application note AN10441: one N-channel enhancement MOSFET per line (a BSS138 is the usual
part), gate to the device's 3.3 V supply, source to the device's 3.3 V side, drain to the
host's side, and pull-ups on each side to that side's own supply. It works in Standard and
Fast mode (to 400 kbit/s) and also isolates a side that is powered down; the open-drain INT
line can use a third MOSFET. Adafruit's 4-channel BSS138 level-shifter breakout (product
757) is this circuit. This is a proposal and may be improved in review, so no boards are changed yet; once it is
settled our own devices move to the two-connector layout in their next revision (none is in
mass production). A device that cannot is still usable over Qwiic by polling, or at Tier 0.

**5 V power** *(proposed, author Dec 19; open for discussion)*. 5 V tolerance is there to
keep a device from being damaged, not to power other parts. A device that needs 5 V from
its host may need a different connector, and for it USB is STRONGLY recommended. Anyone
with a device that needs 5 V and cannot be attached by USB is invited to contact us
(<https://tssfaa.com/contact.html>, main@tssfaa.com): we will devise a USB adapter that
carries what this standard needs and talks to the existing device (open point 25).

**Discovery and rescan** *(proposed, author Dec 19)*. HID over I2C does not discover itself:
an operating-system host has to be told a device's address, its HID descriptor register
and its interrupt line, in a devicetree or an ACPI table, so HID over I2C suits devices
built into a host. For the I2C devices in this standard a host therefore scans the address
block (I2C-ADDRESSES.md §4), starts discovery on every device it finds (the info block,
OIR-I2C.md §8), and SHOULD scan again on every wake from sleep and whenever a device drops
off the bus. What happens when a device drops off, is added or comes back needs analysis
and testing (open point 19).

**USB where feasible** *(proposed, author Dec 19; open for discussion)*. I2C may prove less
robust than assistive devices need: it has no hot-plug signal of its own, and only 128
seven-bit addresses, so address conflicts are common (I2C-ADDRESSES.md). Where USB is
feasible, implement USB; use I2C where it is not (open point 19).

## 7. What changes in the existing documents (done in draft 0.2 unless marked)

* **OIR-I2C.md §8:** `H` 0x48 (+ offset: read the HID descriptor, 32-byte windows),
  `G` 0x47 (+ report ID: read a report, presses latched until read), `O` 0x4F (+ report
  ID + bytes: output report). *All three are under review on I2C (open point 26).* Info block byte 5 bit 3 = "has a HID descriptor". Core
  flags bit 5 = "input reports waiting". **§3:** pull-ups as-is, removable.
* **DESCRIPTOR.md:** unique ID record mandatory; records 0x0C configuration ID and 0x0D
  layout; §5 HID feature report IDs and the serial lines.
* **INTERFACES.md:** HID over I2C for OS hosts; serial lines (§7); SPI and CAN rows.
* **MAPPING.md:** a column for the Braille page (0x41) controls, so that a braille device's
  navigation controls and the eight actions line up (Pan Left/Right ↔ LEFT/RIGHT,
  Rocker Press or Joystick Center ↔ SELECT). *Not done. Decided Dec 20 (author): left out until the
  screen-reader tests of open points 9 and 11 are done.*
* **Text terminals (§4):** DESCRIPTOR.md profile bit 6 and records 0x0E display, 0x0F
  positions; OIR-I2C.md core flag bit 6 output busy, info block byte 5 bit 4 text output,
  command `T` *(braille display work, Dec 15)*.
* **Sliders (§4):** MAPPING.md §3 row for Slider 0x36 and Dial 0x37; DESCRIPTOR.md record
  0x03 bit 11 slider or dial and record 0x08 bit 7 3.5 mm switch inputs (both proposed);
  OIR-I2C.md §5 and §6, one-axis devices *(slider work, Dec 17)*.

## 8. Open points

1. Vendor usage page for the description feature reports.
2. Events: latching on `G` for state-style HID input reports, OR presses since the last
   read into the report (proposed), or a separate pressed-bits field; and whether hosts
   ever get a pop-on-read event queue (Dec 11 open point 1).
3. *Revised Dec 19 (§6):* a 5-pin connector in the ESLOV pin order, with the interrupt, beside the Qwiic
   port, is optional but encouraged, proposed for full or future compliance; polling over
   Qwiic is compliant. *Settled Dec 20 (author):* pin 1 of the 5-pin connector carries 3.3 V, not 5 V as
   ESLOV does, and the connector must be keyed (§6; point 30). Proposed for the logic
   level: 3.3 V required, 5 V tolerance recommended (§6; the ESLOV datasheet states none).
   Still open: the interrupt's polarity and drive (proposed: active low,
   open drain, so several devices can share one host pin), and what asserts and clears it
   (proposed: asserted while input reports are waiting, OIR core flags bit 5; cleared when
   they are read).
4. Descriptor size limits: BLE Report Map 512 bytes; small hosts read in 32-byte windows.
5. Whether a device may change its descriptor at run time other than by re-enumerating.
   Proposed (Dec 19): it may, by taking a new configuration ID and signalling the change
   (§3, Configuration change); the signal on each transport (USB re-enumeration, a BLE
   Service Changed indication, an OIR flag bit, a serial line) is to define, as is how a
   host rejects a configuration.
6. Configuration ID: a record (as here) or inside the 16-byte core.
7. Layout record 0x0D format. *(Dec 19)* HID already has extended keyboard attribute
   usages on the Consumer page, among them Keyboard Physical Layout (0x2C3) and a language
   tag index
   ([Microsoft](https://learn.microsoft.com/en-us/windows/win32/api/ntddkbd/ns-ntddkbd-keyboard_extended_attributes));
   under rule 1, use them where they fit before defining a record. To check against HUT 1.7
   *(may require further review)*.
8. Serial binary option (COBS); SPI and CAN framing details. *(author, Dec 20; open for
   discussion)* SPI and CAN can in principle be done the same ways as I2C (rule 4). For CAN,
   to settle: CAN XL in one frame, a start and stop scheme, or the data length with
   "message x of N"; which CAN generation a device may assume (classic CAN with 8-byte
   frames, CAN FD with 64, CAN XL with 2,048; CAN XL parts are still new); and whether an
   existing transport protocol fits the last option, such as SAE J1939-21 or ISO 15765-2
   *(may require further review)*.
9. Braille: the keys-only VoiceOver test; NVDA and BRLTTY *(may require further review)*.
10. Raw analog values with no HID usage (for example breath pressure): a vendor usage or
    the Sensors page (0x20), to check.
11. Braille display usages: check every page 0x41 number in the HID Usage Tables (Apple's
    appendix calls 0xFA–0xFC "Rotor Set" in its enum and "Router Set" in its examples); cells
    output item as Data (0x91 0x02) or Constant as in Apple's example (0x91 0x03), to test
    with VoiceOver and NVDA *(may require further review)*.
12. Navigation and input modes on text terminals: automatic (Screen Reader Identifier) or a
    user setting; NVDA and Narrator behaviour *(may require further review)*.
13. Pointer default when a device offers both: mouse (proposed; every host takes it with no
    setup) or joystick. A single slider has one axis, so its default is the axis in a
    joystick collection (§4, Sliders).
14. Report ID numbering across devices: proposed 1–9 for a device's class collections (1 its
    main class, 2 keyboard, 3 mouse, 4 joystick), 0x10–0x12 for the description.
15. Whether `T` (on-device text translation) belongs in the standard or stays device-specific.
16. Per-user settings (calibrated range, filter, zones, commit method, dwell time; also the
    Sip-N-Puff's thresholds): a feature report or OIR command to read and write them, or
    settings only on the device. *(slider work, Dec 17)*
17. Composition: whether the host library defines a standard way to bind parts from
    several devices into one control, keyed by unique ID, and how the binding is shown to
    the user. *(slider work, Dec 17)*
18. A HID identity for speech units *(author, Dec 19)*. Speech units are serial text devices
    for now (§4). A screen reader is host software, not a USB device, so it cannot be the
    class a speech unit names; the model to study is the Braille Display page (0x41),
    which screen readers have been adopting one at a time (NVDA, Narrator and TalkBack
    confirmed; JAWS announced) and which carries Screen Reader Control (0x06) and Screen
    Reader Identifier (0x07). A speech page modeled on it
    would need a HID Usage Table review request to the USB-IF. To understand before
    committing: how screen readers use the braille page and what they expect of a speech
    synthesizer *(may require further review)*.
19. I2C discovery and robustness *(author, Dec 19)*. Proposed: the host scans the block,
    starts discovery on every device it finds, and rescans on every wake from sleep and
    whenever a device drops off (§6). To analyze and test: devices dropping off, being
    added and coming back. I2C may not be robust enough for assistive devices; proposed:
    USB where feasible. Needs discussion.
20. Privacy of the unique ID *(author, Dec 19)*. Proposed: the raw microcontroller ID, with
    a privacy note (§3). Open: a derived or resettable ID.
21. Locked-down systems *(author, Dec 19)*. Schools, clinics and workplaces often block USB
    drives and unknown devices. The choices are dedicated, isolated devices, or custom
    devices that work with several configuration channels: for example an assistive-device
    configuration device with USB, I2C, SPI, Ethernet and other ports that retrieves, backs
    up and updates a device's configuration and downloads any logs within the standard.
22. Log files *(author, Dec 19)*. Rule 12 proposes opt-in or disclosed, human-readable
    logs. To define: what is logged, the CSV columns, where the file lives and how it is
    retrieved.
23. Standard profiles *(author, Dec 19)*. Configuration IDs 0x4000–0x40FF are reserved and
    none is defined. To discuss before any device adopts one, so that devices are not
    built to profiles that then change with each revision of the standard.
24. Safety-critical extension *(author, Dec 19)*. Rule 11 sets the default: not for
    safety-critical control. An extension that requires every part of the chain to meet
    FDA or other regulatory requirements, as a subset or superset of this standard, is to
    be investigated when it becomes meaningful. A compliance-grade standards document is
    to follow this one's review, as resources and priorities allow.
25. Devices that need 5 V *(author, Dec 19)*. USB is strongly recommended (§6). Open: a
    different connector for 5 V-powered I2C devices, and a USB adapter that implements
    this standard in front of an existing 5 V device.
26. HID data on I2C and SPI *(author, Dec 19; open for discussion)*. These standards use
    existing standards wherever possible. One exists for HID on I2C: Microsoft's HID over
    I2C 1.0, which Microsoft has made free to implement under its Community Promise.
    **Proposed:** HID descriptors and reports on I2C use HID over I2C 1.0; the OIR
    commands `H`, `G` and `O` are withdrawn if this is adopted; the 8-byte core report
    stays for hosts that poll. To settle:
    * the protocol expects an interrupt line (its ACPI description requires a GPIO
      interrupt), though a host can poll in practice: may a device without the interrupt
      line use it?
    * whether one device can answer both protocols at one address;
    * where a host learns the HID descriptor register (proposed: the OIR info block); an
      OS host is told it by ACPI or a devicetree;
    * hot-plug and several devices on one bus, which the protocol does not describe.

    Sources: [Microsoft Learn, Plug and Play support for I2C](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/plug-and-play-support-and-power-management);
    [Voronova, Human-Interfacing Devices: HID over I2C (Hackaday, 2024)](https://hackaday.com/2024/04/17/human-interfacing-devices-hid-over-i2c/).
    **SPI, our pledge:** if an intellectual-property problem turns up with HID over SPI,
    we will solve it with an interface board that takes SPI to USB or I2C.
27. Key lists: full keyboards and fixed keys *(proposed Dec 20; open for discussion)*.
    HID already lets a device list the keys it can send. The report descriptor names each
    usage, as a bitmap (one bit per key) or as an array (the report sends an index into
    the listed usages), and a host reads it when the device connects. Most keyboards do
    not use this: the boot keyboard descriptor declares a blanket range (usages 0 to 255)
    whatever keys are fitted. **Proposed**, two cases:
    * a device that produces **full keyboard output** uses the standard keyboard
      definition, with its blanket range. That covers chord keyboards and any device that
      acts as the user's interface to a computer: a Sip-N-Puff user connected to a
      computer may send virtually anything;
    * a device with **a few fixed keys** lists only the usages it can send, so the
      descriptor is the key list. Example: an extra-large button pad that sends only up,
      down, left, right, space and enter. This takes rule 2 down to the single key.

    To settle:
    * a fixed-key device that also keeps a boot keyboard: a second, exact report beside
      it, or the key list in a description record. A boot report carries the usage ID
      itself, so it can hold an exact list only for one unbroken run of usages;
    * hosts that use the boot protocol (a BIOS, some small embedded hosts) never read the
      descriptor;
    * record 0x06 (DESCRIPTOR.md §2) lists only usage pages: keep it, drop it, or make it
      the key list for hosts with no descriptor parser;
    * key labels (with open point 7): HID's String Index, String Minimum and String
      Maximum items tie a string to each control. Windows' parser reports them; Linux's
      ignores them. Use them, or keep labels in record 0x0D;
    * which usage page a keypad uses: Keyboard/Keypad (0x07) for keys with a meaning,
      Button (0x09) for numbered buttons, Consumer page Programmable Buttons (0x03) for
      user-defined keys (Linux maps the first 30 to `KEY_MACRO1`–`KEY_MACRO30`).

    Sources: [USB-IF, Device Class Definition for HID 1.11](https://www.usb.org/sites/default/files/hid1_11.pdf),
    §6.2.2.5 (arrays), §6.2.2.8 (string items), Appendix B.1 (boot keyboard) and
    Appendix F.2 (boot hosts);
    [Microsoft Learn, Button capability arrays](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/button-capability-arrays);
    Linux kernel, [hid-core.c](https://github.com/torvalds/linux/blob/master/drivers/hid/hid-core.c)
    and [hid-input.c](https://github.com/torvalds/linux/blob/master/drivers/hid/hid-input.c)
    (read Dec 20, 2026).
28. Default mappings *(proposed Dec 20; open for discussion)*. A device should do
    something useful on any host before anyone configures anything: the first of the
    victory layers ([../README.md](../README.md), Goal). Proposed: each common device
    shape (a D-pad, a button array, a needs board) has a default mapping, so that a
    device and a host can each assume what the other does, with no configuration on
    either side. The first proposals and what is still to settle are in
    [MAPPING.md](MAPPING.md) §6.
29. Group pizza toppings *(working name; proposed Dec 20; open for discussion)*. A host
    and a plugged-in device can each work with more than one standard. Today the
    plugged-in device simply presents as one of them, for example a mouse. Proposed: a
    protocol for the two to exchange what they can do. So instead of saying "I want
    pepperoni", I would say "I want pepperoni, or mushroom, or veggie", and so would the
    host. Each side gives a list of the mappings it accepts or knows, in its order of
    preference, and the two settle on the highest-ranking one that both have. The lists are **weighted**, and by default **the
    assistive input device's weights are the greater**, because it is the key interface point of
    the user experience *(author, Dec 20; first ruled as "the assistive input device's
    order wins")*. Example: a host says it
    understands mouse, trackpad, gamepad, joystick and keyboard; a connected assistive
    input device can present as gamepad, mouse, trackpad and keyboard; so gamepad is
    selected: it is first on the device's list among those the host understands, and the
    device's weights are the greater by default. Three things are important *(author)*:
    * the user's configuration wins any argument (MAPPING.md §1, principle 6);
    * the choice is consistent, so that the user's experience does not change;
    * any assistive input device can be configured not to present certain interfaces,
      because some are not comfortable for the user (the author loves flight-stick
      controls; all his kids prefer gamepad controls).

    This probably should be its own standard, and its usefulness extends well past
    assistive devices. The name: on game nights in college, collecting everyone's "please"
    and "heck no" toppings first got a pizza ordered in ten minutes; before that, the
    pizza place closed while we were still deciding what to order.

    To settle:
    * how the weights are set, stated and combined;
    * whose weights are the greater when neither side is an assistive input device;
    * how a host's list reaches a device. A USB host does not say what it understands, and
      a device declares its interfaces before it knows the host;
    * what a device presents to a host that does not take part: its default mapping
      (point 28);
    * how this fits rules 6 and 9, where a device setting decides how the device presents
      itself.
30. The 5-pin connector and the standard ESLOV connector *(a conflict that needs
    discussion; author, Dec 20)*. The 5-pin connector keeps the ESLOV pin order but
    carries 3.3 V on pin 1 (§6). On the standard ESLOV connector that pin is 5 V. To
    discuss: whether the standard says plainly that the connector is not ESLOV-compatible,
    requires pin 1 to survive 5 V, leaves pin 1 unconnected on devices, or takes a
    different connector. Chaining I2C connectors is encouraged (§6); proposed with it,
    the 3.3 V pins of a device's connectors are joined so that a chain passes power
    through, with one host per bus. A keyed connector does not stop a cable that is wired
    the wrong way round.
31. The I2C address pool *(open; item 13 of the Dec 11 review; author, Dec 20)*. The block
    has four addresses (0x64–0x67), up to ten devices may share a bus, and a host must not
    probe outside the block (I2C-ADDRESSES.md §4). A fifth device therefore needs an
    address that the user has given the host. We may also still want to support some I2C
    devices that do not comply; that leads either to a specific exception or to an
    intermediate board. Up for discussion (I2C-ADDRESSES.md §10).
32. Security and recovery *(proposed, Dec 25)*. The levels, waits, locksmith's way and
    description record of [SECURITY.md](SECURITY.md); its own open points are in its §10.
    It bears on points 16 (settings), 20 (unique ID), 21 (locked-down systems) and 22 (logs).

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-25 | Rule 13 and open point 32: security and recovery (SECURITY.md). Rule 10 points to CONFIGURATION.md. *Not yet reviewed by the author* | The author asked for optional, recommended security through the whole chain, with a way back in |
| 2026-12-20 | The name of the standards is now "Assistive Device Communication Standards for Interoperability" (was "Assistive Device Communication Standards") | The author, Dec 20 |
| 2026-12-20 | Reviewed by the author in a walk-through. Sections 1 to 4: rule 4 changed (SPI and CAN can be done the same ways as I2C; for CAN: CAN XL, a start and stop scheme, or the data length with "message x of N"); sections 2 and 3 as written; section 4 as written, with three tags. Sections 5 to 8: `H`, `G` and `O` marked under review on I2C; "On CAN the frame's own CRC stands in"; 3.3 V carried and 5 V survived, said in one sentence; the section 6 heading; the Braille column of MAPPING.md left out until the screen-reader tests; open point 3 wording; the ESLOV conflict stated as needing discussion, and chaining encouraged (section 6, point 30); the open points accepted as the list, with points 7, 9, 11, 12 and 18 tagged; point 29 revised to weighted lists; point 31 added (the address pool; devices that do not comply) | The author's rulings in the review |
| 2026-12-20 | Open points 27 to 30 added. Section 6: 3.3 V on pin 1 of the 5-pin connector, which must be keyed. Section 2: Open Board Format defined | The author's rulings of Dec 20 |
| 2026-12-19 | Draft 0.2 merged; little-endian locked except for IEEE 11073 messages; section 6 additions (the interrupt connector, 3.3 V logic, 5 V power, discovery, USB where feasible); open points 18 to 26 | The author's review answers of Dec 19 |

A review may or may not have been sufficient. Parts that may require further review are
marked where they stand.
