# HID as the basis of every interface — draft 0.2

*Part of the [Open Input Electronic Signaling Standards](../README.md). Status: **draft for
owner review**, 2026-12-15. Licence: CC BY-SA 4.0 with the [patent pledge](../PATENTS.md).*

**Unreviewed ADHD slop / Brain Dump post AI assistant pass** (2026-12-15)

**What this is.** Today MAPPING.md uses USB HID *usages* as the meaning of every input. This
goes one step further: a device's **USB HID report descriptor** becomes its main
description, and **every interface carries the same descriptor and the same report
bytes**. Our own wire formats (OIR, serial) become thin framings of HID reports, plus the
small 8-byte core report for hosts too small to parse HID.

Triggered by the braille display (owner, 2026-12-15: "use the USB-IF HID Braille page
(0x41) as the basis of the other interfaces … wherever possible"). The braille display's
profile under this rule is in `open_braille_display_pcb/docs/standard_text_terminal.md`.

**Draft 0.2 and the Dec 11 review.** The owner decided on 2026-12-15 that this document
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
   | I2C, host with an OS | HID over I2C (Microsoft; Linux `i2c-hid`); needs an interrupt line | existing | option |
   | I2C, small host | OIR: `H` reads the descriptor, `G` reads a report by ID, `O` writes an output report; the 8-byte core report stays | ours | draft 0.2 |
   | Serial (UART) | text lines: `?`, `??`, `H?`, `G <id>`, `O <id> <hex>`, unsolicited `R <id> <hex>` (§5) | ours | draft 0.2 |
   | SPI | the OIR command set as a select transaction, then a read transaction; mode 0, 1 MHz default. HID over SPI (Microsoft, Windows 11) is the reference for OS hosts *(from the Dec 11 review)* | ours | to define |
   | CAN | classic CAN, HID reports and description split into 8-byte pages, 29-bit identifiers; address claim as SAE J1939-81 with the unique ID as the NAME *(from the Dec 11 review)* | ours | to define |
   | 3.5 mm, XAC | none: one switch, one action (Tier 0) | existing | adopted |

5. **The description travels as HID feature reports** on HID interfaces (vendor page,
   report IDs 0x10 core, 0x11 full, 0x12 status, proposed), and by `I` / `D` on OIR as now.
   The description records carry only what the HID descriptor cannot say (§3).
   This settles DESCRIPTOR.md §7's first open point once the vendor page is chosen.
6. **Pointer devices offer mouse or joystick.** A device with a stick or head pointer
   exposes **Mouse** (Generic Desktop 0x02) or **Joystick** (0x04), chosen by a device
   setting, and changes its descriptor (USB re-enumeration, BLE Service Changed) when the
   user changes it.
7. **Small hosts keep working.** The OIR 8-byte core report, with the eight actions and
   the pointer, remains mandatory on I2C. A host that reads only OIR Level 1 (OIR-I2C.md §2)
   never needs HID.
8. **Devices meant for events are wired first.** Hundreds of units in one hall contend for
   the same radio spectrum, so nothing a device needs to work may depend on Wi-Fi or
   Bluetooth. USB is the primary link; BLE HID is a three-state setting, off by default
   (the rule chord_braille already follows, docs/device-inventory.md §3). *(braille display
   work, Dec 15)*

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
* **Hosts that pass input on.** The Talker and Chordasaurus are hosts. A phrase is a series
  of keystrokes; they can send it up to another host as a HID keyboard. Talker phrase sets
  also export as Open Board Format (.obf, .obz), a de facto file format, not a wire
  protocol.

## 3. Identity and caching *(from the Dec 11 review)*

* **Unique ID, mandatory.** Every assistive device has a 64-bit unique ID (DESCRIPTOR.md
  record 0x0A, now MUST), taken from the microcontroller's unique ID. The same value is the
  USB serial-number string and the BLE Device Information serial number. Hosts tell
  devices apart by unique ID, never by product string or name. An address (I2C, CAN, USB)
  is only a mailbox that can change.
* **Configuration ID.** A 16-bit ID, after the configuration pattern of ISO/IEEE
  11073-20601 (cited, not implemented): 0x0001 to 0x3FFF are standard profiles published
  here (one switch, two switch, four-way, pointer, keys); 0x4000 to 0x7FFF are
  device-specific and **change whenever the HID descriptor or the description changes**.
  It is DESCRIPTOR.md record 0x0C.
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
  recognise an assistive device. Its definition in HUT 1.7 still has to be read.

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
  braille HID reference, to check against the HID Usage Tables (open point 11).
* **Two modes.** With a screen reader attached, the device's controls go out as Braille-page
  controls (navigation mode); otherwise as arrow keys, Enter and the mouse or joystick (input
  mode). How the device knows: Apple's screen readers write the Screen Reader Identifier
  feature (usage 0x07) on connect; NVDA and Narrator to check (open point 12).
* **On OIR** a small host writes cells with `O 1 <cells>`, reads routing keys and controls
  with `G 1` (presses latched until read), and still gets the encoder and joystick as the
  eight actions and the pointer in the 8-byte core. Core flag bit 6 = output busy. Optional
  `T` (start, length, UTF-8 text) lets a device that translates text itself take text.
* **Character displays** use the Auxiliary Display page (0x14). **Speech units** have no HID
  output usage: they take serial text lines and `T` (Esp32_p4_TTS is the first).
* **Description:** profile bit 6 Text terminal; record 0x0E display (kind, cells, rows, dots,
  segments, cells per segment, routing keys per cell, full refresh time, flags); record 0x0F
  positions (DESCRIPTOR.md §2.2).
* **First implementation:** the modular braille display kit
  (open_braille_display_pcb, `fw/hid_descriptor.py`: about 256 bytes for 20 cells; reports
  20 bytes out, 5 in for the braille collection, 8 keyboard, 4 mouse or 5 joystick).

## 5. Wire rules for our framings *(from the Dec 11 review)*

* **Little-endian** for every multi-byte integer, locked, with no flag. Bit 0 is the least
  significant bit; bitmaps start at bit 0 of the first byte. This matches USB HID.
* **CRC-8** (polynomial 0x07, initial 0, the SMBus PEC; check value 0xF4 for `123456789`)
  on every description record stream and on every OIR or serial reply that carries a HID
  descriptor window or a report (`H`, `G`), seeded with the command byte the host sent, so
  a reply to the wrong command fails the check. USB and Bluetooth HID add none (the
  transport checks). On classic CAN the frame's own CRC stands in.
* **32-byte windows.** On OIR the descriptor, the description and long reports are read in
  windows of at most 32 bytes (the AVR Wire buffer and the SMBus block limit). The primary
  configuration fits in one window.
* **Serial lines.** `?` returns the core description, `??` the description records, `H?`
  the HID descriptor, `G <id>` an input report, `O <id> <hex>` writes an output report,
  and the device may send `R <id> <hex>` unasked. Every reply line ends with its CRC-8 in
  hex. A binary option (COBS framing) is still open.

## 6. I2C electrical *(from the Dec 11 review)*

Follow Qwiic and STEMMA QT practice: every device installs its pull-ups as-is (typically
10 kΩ) on a cut jumper or solder bridge, so they are easy to remove; ten devices on one bus
is the limit. A device has its report ready before the host asks and stretches the clock
no more than 1 ms. Details in OIR-I2C.md §3. Addressing, collisions and automatic
assignment stay in I2C-ADDRESSES.md (automatic assignment deferred; one scheme shared with
CAN).

## 7. What changes in the existing documents (done in draft 0.2 unless marked)

* **OIR-I2C.md §8:** `H` 0x48 (+ offset: read the HID descriptor, 32-byte windows),
  `G` 0x47 (+ report ID: read a report, presses latched until read), `O` 0x4F (+ report
  ID + bytes: output report). Info block byte 5 bit 3 = "has a HID descriptor". Core
  flags bit 5 = "input reports waiting". **§3:** pull-ups as-is, removable.
* **DESCRIPTOR.md:** unique ID record mandatory; records 0x0C configuration ID and 0x0D
  layout; §5 HID feature report IDs and the serial lines.
* **INTERFACES.md:** HID over I2C for OS hosts; serial lines (§7); SPI and CAN rows.
* **MAPPING.md:** a column for the Braille page (0x41) controls, so that a braille device's
  navigation controls and the eight actions line up (Pan Left/Right ↔ LEFT/RIGHT,
  Rocker Press or Joystick Center ↔ SELECT). *Not done: to decide.*
* **Text terminals (§4):** DESCRIPTOR.md profile bit 6 and records 0x0E display, 0x0F
  positions; OIR-I2C.md core flag bit 6 output busy, info block byte 5 bit 4 text output,
  command `T` *(braille display work, Dec 15)*.

## 8. Open points

1. Vendor usage page for the description feature reports.
2. Events: latching on `G` for state-style HID input reports, OR presses since the last
   read into the report (proposed), or a separate pressed-bits field; and whether hosts
   ever get a pop-on-read event queue (Dec 11 open point 1).
3. HID over I2C needs an interrupt pin, which STEMMA QT / Qwiic lacks: a 5-pin or header
   option, or polling-only OIR on Qwiic.
4. Descriptor size limits: BLE Report Map 512 bytes; small hosts read in 32-byte windows.
5. Whether a device may change its descriptor at run time other than by re-enumerating.
6. Configuration ID: a record (as here) or inside the 16-byte core.
7. Layout record 0x0D format.
8. Serial binary option (COBS); SPI and CAN framing details.
9. Braille: the keys-only VoiceOver test; NVDA and BRLTTY.
10. Raw analog values with no HID usage (for example breath pressure): a vendor usage or
    the Sensors page (0x20), to check.
11. Braille display usages: check every page 0x41 number in the HID Usage Tables (Apple's
    appendix calls 0xFA–0xFC "Rotor Set" in its enum and "Router Set" in its examples); cells
    output item as Data (0x91 0x02) or Constant as in Apple's example (0x91 0x03), to test
    with VoiceOver and NVDA.
12. Navigation and input modes on text terminals: automatic (Screen Reader Identifier) or a
    user setting; NVDA and Narrator behaviour.
13. Pointer default when a device offers both: mouse (proposed; every host takes it with no
    setup) or joystick.
14. Report ID numbering across devices: proposed 1–9 for a device's class collections (1 its
    main class, 2 keyboard, 3 mouse, 4 joystick), 0x10–0x12 for the description.
15. Whether `T` (on-device text translation) belongs in the standard or stays device-specific.
