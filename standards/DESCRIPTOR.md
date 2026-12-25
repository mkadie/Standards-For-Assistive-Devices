> **Reviewed by the author on 2026-12-20** ([Revision history](#revision-history)). A review may or may not have been sufficient.

# The device description and capability matching — draft 0.2 (proposal)

*Part of the [Assistive Device Communication Standards for Interoperability](../README.md). Status:
**proposal, reviewed by the author on 2026-12-20**. Licence: CC BY-SA 4.0
([LICENSE.md](../LICENSE.md)).*

**The goal:** any compliant host, or any compliant device that acts as a host (a hub, a
bridge), can **ask a device what it is and what it can do**. From the answer alone it
can match the device to its own controls, with no knowledge of that device. A new
device then just works.

## 1. What exists already, and what this adds

| | already in the draft | added here |
|---|---|---|
| short name | 6 ASCII bytes in the OIR info block (OIR §8) | a longer UTF-8 name as well |
| capabilities | levels (actions / pointer / keys), the actions the device can produce, pointer range, current draw | **capability profiles** (§3), input methods, gesture labels per action, pointer detail, feedback outputs, other interfaces offered, IDs |
| interfaces | I2C only | **one description, the same bytes on every two-way interface** (§5) |
| matching | not defined | **a matching rule every host follows** (§4) |

The 16-byte OIR info block stays as it is. It is the **core description**: enough to
match. The **full description** (§2.2) is optional, for showing help and for finer
choices.

## 2. The description

### 2.1 Core description (MUST): the 16-byte info block

Exactly as OIR §8 (spec version, levels, actions bitmask, pointer range, current,
address source, 6-character name). Every other interface carries the same 16 bytes
(§5). **A host can match a device from these 16 bytes alone.**

Levels (OIR-I2C.md §2: actions, pointer, keys) say what a device sends. Tiers
(HID-BASIS.md §2) say how much a host can learn. They are different scales *(added Dec 20)*.

### 2.2 Full description (SHOULD): a list of records

A byte stream of at most 255 bytes:

| bytes | content |
|---|---|
| 0 | total length of the stream, including this byte and the CRC |
| 1 | description format version (1) |
| 2 … n−2 | records: **type** (1 byte), **length** (1 byte), **value** |
| n−1 | CRC-8 of bytes 0 … n−2 (polynomial 0x07, initial 0, as in I2C-ADDRESSES.md §5) |

A host **MUST skip record types it does not know**, using the length. Then new record
types never break old hosts.

| type | record | value |
|---|---|---|
| 0x01 | **name** | UTF-8, up to 32 bytes, for example `Sip-N-Puff cap` |
| 0x02 | **profiles** | 2 bytes: the capability profile bits of §3 (the host can also derive them; the device states them so a host need not) |
| 0x03 | **input methods** | 2 bytes, bitmask of what the user does: 0 switch / button, 1 sip, 2 puff, 3 head motion, 4 joystick, 5 eye gaze, 6 touch, 7 voice, 8 muscle (EMG), 9 chord keyboard, 10 scanning (the device scans on its own), 11 slider or dial *(proposed, draft 0.2)*, 12–15 reserved |
| 0x04 | **gesture label** | 1 byte action bit (OIR §5), then a short UTF-8 label of what the user does for it: `sip`, `puff`, `turn left`, `long puff`. One record per action. Lets a host show "sip = select" without knowing the device |
| 0x05 | **pointer** | byte 0: bit 0 absolute / relative, bit 1 head (angles), bit 2 stick; byte 1: range in degrees or 0; byte 2: suggested polling rate in Hz |
| 0x06 | **keys** | the HID usage pages the device can send (2 bytes each), for Level 3 *(open: an exact key list, HID-BASIS.md §8 point 27)* |
| 0x07 | **feedback** | bitmask of outputs the host may drive later: 0 LED, 1 sound, 2 vibration, 3 display, 4 speech. Commands for them are future work |
| 0x08 | **interfaces** | a bitmask, little-endian, of everything this device offers, **2 bytes at least** *(author, Dec 20; a 4-byte bitmask for future-proofing is for discussion)*: 0 USB HID, 1 Bluetooth HID, 2 3.5 mm outputs, 3 I2C OIR, 4 serial, 5 Qw/ST Pad emulation, 6 Seesaw emulation, 7 3.5 mm switch inputs (a jack the user plugs a switch into, to add SELECT or a click; *proposed, draft 0.2*), 8 HID over I2C, 9 SPI, 10 CAN, 11 Ethernet, 12 Wi-Fi *(8 to 12 proposed, Dec 20)*, 13–15 reserved; then 1 byte, the number of 3.5 mm outputs. The record's length says how long the bitmask is: every byte but the last |
| 0x09 | **IDs** | USB vendor and product ID, 2 + 2 bytes LE (for example from pid.codes, VID 0x1209); then firmware version major, minor |
| 0x0A | **unique ID** | 8 bytes (as I2C-ADDRESSES.md §6). **Mandatory from draft 0.2**; the same value is the USB serial-number string (HID-BASIS.md §3). Not an IEEE EUI-64 unless the device carries a registered one for 11073 conformance (HID-BASIS.md §3) |
| 0x0B | **configuration hint** | UTF-8, up to 32 bytes: where the user changes the mapping, for example `Settings: hold sip 3 s` |
| 0x0C | **configuration ID** | 2 bytes LE: 0x4000–0x40FF a standard profile, 0x4100–0x7FFF device-specific; changes whenever the HID descriptor or this description changes, and is never reused for a different one. 0x0000 reserved; 0x0001–0x3FFF and 0x8000–0xFFFF are not used (IEEE 11073-20601-2026 allocates them). Hosts cache by unique ID + configuration ID (HID-BASIS.md §3, draft 0.2) |
| 0x0D | **keyboard layout** | layout and key labels of an assistive keyboard *(format to define; HID-BASIS.md §4 and §8 points 7 and 27)* |
| 0x0E | **display** | text terminals (HID-BASIS.md §4), 9 bytes: kind (1 refreshable braille, 2 character display, 3 speech), cells per row, rows, dots per cell (6 or 8; 0 if not braille), segments fitted (0 = not modular), cells per segment, routing keys per cell (0 or 1), full refresh time in 10 ms units, flags (bit 0 the device translates text, `T`; bit 1 cells can be written from an offset). Everything a host needs is also in the HID descriptor; this is the readable summary *(draft 0.2, braille display work)* |
| 0x0F | **positions** | 3 bytes: number of position keys (uint16 LE), meaning (1 = cell routing, 2 = free positions) *(draft 0.2, braille display work)* |
| 0x10 | **security** | 4 bytes: level now, highest level offered, ways back in, state ([SECURITY.md](SECURITY.md) §8). Readable while the device is locked; holds no secrets *(proposed, Dec 25)* |
| 0x11–0x7F | reserved for this standard | |
| 0x80–0xFE | vendor-specific | free; hosts that do not know the vendor skip them |
| 0xFF | reserved | |

## 3. Capability profiles

A profile is a named set of actions and levels that a host can design for. Profile bits
(record 0x02, and derivable from the core description):

| bit | profile | needs | typical host use |
|---|---|---|---|
| 0 | **One switch** | SELECT | automatic scanning: the host steps through choices, SELECT picks |
| 1 | **Two switch** | SELECT + one "next" (RIGHT or DOWN) | step scanning: "next" moves, SELECT picks |
| 2 | **Four-way** | UP, DOWN, LEFT, RIGHT, SELECT | menus, grids, most games |
| 3 | **Full actions** | Four-way + BACK + HOME | complete UI navigation |
| 4 | **Pointer** | Level 2 | cursor, aiming |
| 5 | **Keys** | Level 3 | text entry |
| 6 | **Text terminal** | a display record (0x0E) and a way to write it (HID output report, OIR `O` or `T`, serial) | show text, menus or AAC output in braille, on a character display or as speech *(draft 0.2)* |
| 7–15 | reserved | | |

A device has a profile when it can produce everything that profile needs. Profiles
nest: Four-way also satisfies Two switch and One switch.

## 4. Matching: what a host does (no knowledge of the device)

1. **Ask.** Read the core description. On I2C, this is the `I` command at each block
   address. Read the full description if the host wants help text.
2. **Choose a mode.** The host lists the profiles it supports, best first (for example
   Four-way, then Two switch, then One switch). It uses **the best profile the device
   has**. *Revised (author, Dec 20):* the choice should come from **weighted lists**, the
   host's and the device's, with the assistive input device's weights the greater by default.
   Until a device can state weights (a record to define; HID-BASIS.md §8 point 29), the
   host's order decides. Profiles are capability sets, and they nest; which presentation a
   device takes (mouse, gamepad, keyboard) is the question of point 29.
3. **Map once.** Within that profile, map actions to the host's controls by
   [MAPPING.md](MAPPING.md). Ignore actions outside the profile.
4. **Explain.** If the device sent gesture labels, show them, for example "sip = select,
   puff = back".
5. **Never depend on names or IDs.** A host MUST be usable with a device it has never
   seen. Names are for display. IDs MAY only be used for known-quirk fixes, never to
   refuse a device. The unique ID tells two units apart and keys the host's cache
   (HID-BASIS.md §3); it never decides whether a device is accepted *(added Dec 20)*.
6. **No match.** If the device has none of the host's profiles, the host says so on
   screen and carries on with its own controls.

A **device asking another device** (a hub that merges two switches, a bridge from OIR to
USB) follows the same steps. It then describes **itself** with the combined
capabilities.

## 5. How each interface carries the description

| interface | core description | full description |
|---|---|---|
| **I2C (OIR)** | command `I`, then read 16 bytes (OIR §8); the HID descriptor by command `H` *(under review, HID-BASIS.md §8 point 26)* | command `D` 0x44 + an offset byte, then read up to 32 bytes from that offset. Repeat with offset + 32 until the length in byte 0 is reached. Small hosts never need a buffer larger than 32 bytes |
| **USB HID / Bluetooth HID** | a HID **feature report**, report ID 0x10, on a vendor-defined usage page *(page to fix; proposed)* carrying the 16 bytes | feature report 0x11 carrying the stream; 0x12 status *(proposed)*. The HID report descriptor is the main description (HID-BASIS.md); this only adds what HID cannot say (unique ID, configuration ID, profiles, gesture labels, layout) |
| **Serial / UART** | the line `?` gets back `OIES 16 <32 hex digits>` | `??` gets back `OIES D <hex of the stream>`; `H?` gets the HID descriptor; `G <id>`, `O <id> <hex>` and unsolicited `R <id> <hex>` carry reports; each reply line ends with its CRC-8 (HID-BASIS.md §5) |
| **Qw/ST Pad, Seesaw emulation** | none: the host believes it is talking to that product | none |
| **3.5 mm switch, XAC** | none: one switch carries one action. The host configures it | none |

`OIES` is a fixed token. It is the initials of the standards' earlier working title, Open
Input Electronic Signaling, and it stays as it is, as `OIR` does *(author, Dec 20)*.

## 6. Precedents

| precedent | what it does | taken |
|---|---|---|
| USB device and HID report descriptors | the device describes its usages; any host can use it | the idea, and HID usages for keys |
| Linux input capability bits (evdev) and udev's device classification *(may require further review)* | a joystick or keyboard is recognised by which keys and axes it reports, not by name | match by capability, never by name |
| MIPI I3C BCR / DCR | 2 bytes in the address assignment say what kind of device it is *(details may require further review)* | a small fixed core |
| SMBus UDID | a 128-bit ID with capability and vendor fields | unique ID and IDs record |
| Type-length-value encodings (BLE advertising, many others) | unknown fields can be skipped | the record format |
| Adafruit Seesaw / SparkFun Qwiic ID registers | a fixed ID byte so drivers can check the chip | the `OIR` signature in the core |

## 7. Open points

* The vendor usage page for the feature reports (§5; report IDs proposed in draft 0.2).
* Whether a few more profiles are worth naming (for example "Two switch with BACK").
* Commands for the feedback outputs (record 0x07).
* Record 0x06 lists only usage pages: keep it, drop it, or make it the exact key list
  (HID-BASIS.md §8 point 27, proposed Dec 20).
* Conformance tests: the tester (issue #6) should read the descriptions and check the
  lengths, the CRC and that the profiles match the actions.

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-25 | Record 0x10, security, proposed; the reserved range now starts at 0x11. *Not yet reviewed by the author* | The author asked for optional, recommended security through the whole chain, with a way back in |
| 2026-12-20 | The name of the standards is now "Assistive Device Communication Standards for Interoperability" (was "Assistive Device Communication Standards") | The author, Dec 20 |
| 2026-12-20 | Reviewed by the author. Section 3: "7–15 reserved" (was "6–15", an error). Record 0x08, interfaces: the bitmask is 2 bytes at least, with bits 8 to 12 for HID over I2C, SPI, CAN, Ethernet and Wi-Fi; a 4-byte bitmask is for discussion. Section 4: the choice of profile should come from weighted lists, with the assistive input device's weights the greater by default; the unique ID never decides whether a device is accepted. `OIES` kept as a fixed token. Levels and tiers told apart. Two unchecked items tagged | The author's rulings in the review |
| 2026-12-19 | Draft 0.2: unique ID mandatory; configuration ID in the IEEE 11073 ranges; records 0x0C to 0x0F; feature report IDs and serial lines | The author's review answers of Dec 19 |

A review may or may not have been sufficient. Parts that may require further review are
marked where they stand.
