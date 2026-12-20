# Assistive device communication standards: review and recommendation

Dec 11, 2026 · @T-Rex · draft 2 (draft 1: Dec 6)

> **Unreviewed ADHD Brain Dump post AI assistant pass** (label added 2026-12-15)

> **Status, 2026-12-15: superseded in part.** The owner decided that the HID standard of
> Dec 15, [../standards/HID-BASIS.md](../standards/HID-BASIS.md) (draft 0.2), supersedes this
> review. The decisions below that add to it are carried into the standard. The rest are
> listed under "Superseded by the Dec 15 HID standard". The review itself is kept as it was
> on Dec 11, as the record behind the standard.

## Carried into the standard (draft 0.2)

| Dec 11 decision | where it is now |
|---|---|
| Tiers 0, 1, 2; Tier 0 silent, no identification burst | HID-BASIS §2 |
| Three roles: assistive device, host, tester | HID-BASIS §2 |
| Phrases are keystrokes; Talker and Chordasaurus are hosts; OBF export | HID-BASIS §2 |
| Mandatory 64-bit unique ID; USB serial number = unique ID; hosts match by ID, never name | HID-BASIS §3; DESCRIPTOR.md record 0x0A |
| IEEE 11073-20601 configuration ID pattern (0x0001–0x3FFF standard, 0x4000–0x7FFF device) and host caching | HID-BASIS §3; DESCRIPTOR.md record 0x0C (caching now covers the HID descriptor too). Ranges moved on Dec 19, after reading IEEE 11073-20601-2026: our standard profiles take 0x4000–0x40FF, device-specific IDs 0x4100–0x7FFF, because 11073 gives 0x0001–0x3FFF to its own device specializations |
| Little-endian locked (except 11073 compliance messages) | HID-BASIS §5 |
| CRC-8 (0x07, SMBus PEC) on every record, seeded with the command byte; CAN uses its own CRC | HID-BASIS §5; OIR-I2C.md §8 (`H`, `G` replies) |
| 32-byte single transfer for the primary configuration | HID-BASIS §5 (32-byte windows) |
| Serial `?` and `??` lines | HID-BASIS §5; DESCRIPTOR.md §5 (now beside `H?`, `G`, `O`, `R`) |
| SPI: same records as I2C, mode 0, 1 MHz; HID over SPI as reference | HID-BASIS §1 rule 4 (to define) |
| CAN: 8-byte pages, 29-bit IDs, J1939-81 address claim with the unique ID as NAME | HID-BASIS §1 rule 4 (to define) |
| Pull-ups installed as-is, removable; ten devices per bus; clock stretching ≤ 1 ms | HID-BASIS §6; OIR-I2C.md §3 |
| I2C block 0x64–0x67; addressing by unique ID; automatic assignment deferred; one-at-a-time fallback; one scheme with CAN | unchanged in I2C-ADDRESSES.md; HID-BASIS §6 |
| Assistive keyboards declare layout and key labels | HID-BASIS §4; DESCRIPTOR.md record 0x0D (to define) |
| Braille: test a keys-only HID braille descriptor on VoiceOver; check NVDA and BRLTTY | HID-BASIS §4, open point 9 |
| Assistive Control usage 0x10 as candidate top-level collection | HID-BASIS §4 |
| Eye and head tracker page 0x12 confirmed | docs/device-inventory.md §1 |
| Open points: events, STOP gap rule, configuration ID placement, framing | HID-BASIS §8 |

## Superseded by the Dec 15 HID standard

| Dec 11 decision | replaced by |
|---|---|
| The Tier 2 configuration bundle (TLV records) is the device's self-description | The HID report descriptor is the main description; the records carry only what HID cannot say (HID-BASIS §1 rule 5, §3) |
| Switches record: up to 16 logical switches, each with a default HID usage and label | Buttons and usages in the HID descriptor; labels stay in the gesture label record (DESCRIPTOR.md 0x04) |
| Analog channels record: kind (raw, relative, absolute), signed, minimum, maximum, rate | HID descriptor items: usage, logical minimum and maximum, relative or absolute flag; raw values with no usage are open point 10 |
| Analog page letter V on OIR (moved from A) | HID input reports read with `G` carry analog values; no separate analog page |
| Where to put switches beyond the eight actions in the OIR report (open point 7) | HID input reports read with `G`; the 8-byte core keeps the eight actions |
| HID over I2C only for a device inside a PC or single-board computer; the UNO Q microcontroller reads OIR | HID over I2C offered to any OS host, including UNO Q hosts and the braille kit; small hosts still use OIR (HID-BASIS §1 rules 4, 7) |
| Chordasaurus sends a HID keyboard by default, Braille page 0x41 only as an optional upstream profile | Boot keyboard plus a Braille-page braille-keyboard collection beside it (HID-BASIS §4); the VoiceOver test is carried |
| UART: `??` returns the whole description as the way to learn a device | `H?` returns the HID descriptor; `??` returns only the records |

Still open from this review and not yet placed: the COBS binary option for UART, the
address pool beyond four addresses (open point 13), and the assign command's format (open
point 14). These are listed in HID-BASIS §8 and I2C-ADDRESSES.md.

## Added from the braille display work (Dec 15 to 17)

The modular braille display (open_braille_display_pcb) was the first device designed under
the HID standard, and the first output device. What it added to the standard:

| Insight | Where it is now |
|---|---|
| HID is the basis of every interface: one descriptor, the same report bytes on USB, BLE, HID over I2C, OIR (`H`, `G`, `O`) and serial | HID-BASIS §1 rules 1, 4, 5 |
| Black box: hosts see effects (cells, positions, actions, pointer), never mechanisms (segments, coils, encoders); mechanism detail is optional | HID-BASIS §1 rule 3 |
| Optional parts are absent from the descriptor, not present and silent | HID-BASIS §1 rule 2 |
| A stick or head pointer comes up as a mouse or a joystick, by a device setting; mouse proposed as default | HID-BASIS §1 rule 6; open point 13 |
| Text terminal class: braille displays (Braille page 0x41: cells, routing keys, pan, rocker, joystick controls), character displays (Auxiliary Display page 0x14), speech units (serial and `T`) | HID-BASIS §4, Text terminals |
| Navigation mode (screen reader attached) and input mode (arrows, Enter, mouse) for the same controls | HID-BASIS §4; open point 12 |
| Profile bit 6 Text terminal; records 0x0E display and 0x0F positions (segments only as optional detail) | DESCRIPTOR.md §2.2, §3 |
| OIR: core flag bit 6 output busy; info block byte 5 bit 4 text output; optional `T` | OIR-I2C.md §4, §8 |
| Devices meant for events are wired first; BLE HID three-state, off by default | HID-BASIS §1 rule 8 |
| HID over I2C needs an interrupt line, which STEMMA QT lacks; the braille kit puts it on its 2×5 host header | HID-BASIS open point 3 |
| Inventory of our 16 repositories against existing HID standards, and the compliance pull requests to open after review | docs/device-inventory.md |
| Report ID numbering across devices (1–9 class collections, 0x10–0x12 description) | HID-BASIS open point 14 |

## Added from the slider input work (Dec 16 to 17)

The slider input idea (Dec 16 and 17) adds a new kind of device: a position control, prototyped from a spare of the slider CAN simulator built for the Jay Leno 1914 Detroit Electric dash bring-up, paired with a big button, a rubber chicken or a Sip-N-Puff to replace a mouse or joystick. What it added to the standard:

| Insight | Where it is now |
|---|---|
| Sliders and dials use Generic Desktop Slider 0x36 and Dial 0x37, absolute, in a joystick collection; two sliders as a pointer use X and Y | HID-BASIS §4 Sliders; MAPPING.md §3 |
| A position device offers its axis, a mouse or joystick (by position or by rate), or actions only, by a device setting; a single slider defaults to the axis | HID-BASIS §1 rule 6, §4 Sliders; open point 13 |
| A slider turns its position into actions itself, as a pointer does: zones with hysteresis step UP and DOWN, and a commit (dwell, release, end stop or input jack) is SELECT; on the OIR core it reports on X with Y = 0 | HID-BASIS §4 Sliders; OIR-I2C.md §5, §6 |
| Calibration, filter, rate limit, zones and commit method are settings on the device and travel with the user; the host sees the calibrated result | HID-BASIS §4 Sliders; open point 16 |
| Hosts compose one control from several devices (axis from a slider, click from a switch), matched by unique ID; a device can compose for itself with a 3.5 mm switch input jack | HID-BASIS §2; DESCRIPTOR.md record 0x08 bit 7 (proposed); open point 17 |
| Input method bit 11, slider or dial | DESCRIPTOR.md record 0x03 (proposed) |
| The tester sends synthetic input traces (tremor, jerk, drift) to test host filtering and commit logic | HID-BASIS §2; docs/device-inventory.md (Magic-Debugging-Device) |
| The slider controller as the first one-axis device; its vehicle CAN messages are not this standard's CAN framing | docs/device-inventory.md §2 |

## Bottom line

No existing standard lets an assistive device describe itself to a host it has never met, over every common interface. So we adopt the existing standards at each edge and define one umbrella, the **Open Input Electronic Signaling Standards** (repository: mkadie/Standards-For-Assistive-Devices), that carries the same meaning and the same self-description over USB, Bluetooth LE, I2C, SPI, UART and CAN.

- **Goal:** any assistive device, on any of these interfaces, can be queried and used by a host whose driver was written before the device existed. Example: the Sip-N-Puff plugged into the UNO Q by USB, I2C or SPI just works.
- **Input model:** every core input reduces to N logical switches plus a few analog values, all integers. Phrases are series of keystrokes built from switches; hosts such as the Talker and Chordasaurus can pass them up to another host.
- **Self-description:** taken from the configuration negotiation of ISO/IEEE 11073-20601. The device announces a configuration ID; a host that knows the ID starts at once; a host that does not asks for the configuration bundle once and keeps it.
- **Identity:** every assistive device has a 64-bit unique ID. An address is only a mailbox that can change, as in SAE J1939.
- **Wire rules:** little-endian everywhere, CRC-8 (the SMBus PEC polynomial) on every record, and on I2C the address block 0x64 to 0x67 with default 0x64.
- **Contact closures (3.5 mm jack, digital I/O):** Tier 0. They carry no identity, by design, so the Xbox Adaptive Controller (XAC) and switch interfaces keep working.
- **Formal accessibility standards:** none to implement. Every part of ISO/IEC 24752 is withdrawn, ISO 9999 is a classification, and IEEE 11073 is a pattern to follow rather than a protocol to implement.

## Roles

Every product in the ecosystem has exactly one of three roles.

| Role | What it is | Examples |
|---|---|---|
| Assistive device | Produces input. Follows this standard on every interface it has. All our assistive devices will move to it as soon as it is fixed. | Sip-N-Puff, switch box, eye or head tracker, chord keys, assistive keyboards |
| Host | Uses assistive devices and gets a reference library. May pass input up to a further host, acting as an assistive device to it. | T-Rex Talker, Chordasaurus, UNO Q, Ventuno Q, Tufty badge, PC |
| Tester | Neither device nor host. Runs the host software to plug assistive devices in and verify them against the standard. | HIL tester (MDD) |

## Tiers of conformance

A host gets as much as the interface can carry, and never less than Tier 0.

| Tier | Interfaces | What the host learns | Works with |
|---|---|---|---|
| 0: contact closure | 3.5 mm jack, digital I/O lines | Nothing. The user picks the profile on the host (which switch means what). | XAC, Sony Access controller, Hori Flex, every switch interface |
| 1: standard report | USB or BLE HID keyboard, mouse, gamepad; the OIR core read on I2C | The eight standard actions, pointer, typed keys | Any PC, phone or tablet; any OIR host |
| 2: described | Any two-way interface | The configuration bundle: switches with their default keys and labels, analog channels with their kind and range, unique ID | Our hosts and anyone using the reference library |

We looked at sending an identification burst over the digital lines at power-up. It is rejected: an XAC or switch interface would read the burst as presses. Tier 0 stays silent, and identification travels only on a data port. A device that has both offers its closures as a legacy output beside the data port.

## How IEEE 11073 fits

IEEE Std 11073-20601-2026 (the Optimized Exchange Protocol; approved Sep 25, 2026, published Nov 13, 2026, a revision of the 2019 edition; our reference edition, purchased Dec 19, 2026) is the application profile for personal health devices. Its domain is health telemetry such as scales and glucose meters, and its ASN.1 encoding and object model are too heavy for a CircuitPython target. Its connection model solves our exact problem, so we adopt the pattern and cite the standard.

- **Agent and manager** are our assistive device and host.
- **Standard and extended configurations.** In 11073-20601 the agent names a configuration ID when it connects. A manager that recognises the ID starts at once; one that does not has the agent send its configuration report first, then keeps it. Standard configuration IDs (0x0001 to 0x3FFF) are fixed by the 11073-104zz device specializations, 100 IDs each, and the unused ones are reserved; extended ones (0x4000 to 0x7FFF) are chosen by the device and must never be reused for a different configuration. 0x0000 is the manager's response and 0x8000 to 0xFFFF are reserved (clauses 7.4.3.6 and A.8).
- **What we take:** a 16-bit configuration ID, every value inside the 11073 extended range so a device that later needs 11073 conformance keeps it as it is. IDs 0x4000 to 0x40FF are standard profiles published here (one switch, two switch, four-way, pointer, keys). IDs 0x4100 to 0x7FFF are device-specific and change whenever the bundle changes. 0x0000 is reserved. The host caches each bundle under the device's unique ID and configuration ID, as 11073 lets a manager tell extended configurations apart by System-Id or by manufacturer, model and serial number.
- **Configuration change (from the 2026 edition):** an agent whose configuration changes releases with the reason configuration-changed and associates again with its new ID; a manager that cannot use a configuration releases with configuration-rejected (new in 2026) and the agent may offer another. We take the same pattern for mode switches (HID-BASIS §3).
- **Unique ID and System-Id:** the 11073 System-Id is 64 bits but must be an IEEE EUI-64 with an OUI from the IEEE Registration Authority. Our unique ID, taken from the microcontroller, is not one; a device that needs 11073 conformance carries a registered EUI-64 in the same field.
- **Byte order:** the 11073 encoding (MDER) is big-endian only; little-endian stays locked for everything except messages for 11073 compliance (owner, Dec 19).
- **What we leave out:** the MDER encoding, the object model and nomenclature codes, and the association state machine.
- **Related:** ISO/IEEE 11073-10471:2024 (independent living activity hub) normalises binary sensors, including a personal emergency response button, for a manager. It is the nearest 11073 relative of a switch, but it is for monitoring, not input. Reference only.

11073 documents are sold by ISO and IEEE. This standard cites them and copies none of their text. The owner holds a licensed copy of IEEE Std 11073-20601-2026 for due diligence; anyone claiming 11073 conformance needs their own copy.

## One meaning, every interface

The same records travel on every interface; only the framing changes.

| Interface | Framing | Address and identity | Description carried by | Status |
|---|---|---|---|---|
| USB | Composite HID: a standard keyboard, mouse or gamepad interface (Tier 1) plus a vendor-defined collection with feature reports (Tier 2) | USB enumeration; serial-number string = unique ID | Feature reports (DESCRIPTOR.md section 5) | Adopt |
| Bluetooth LE | HID over GATT, same reports | Bonding; unique ID in the Device Information service | Same as USB | When a device goes wireless |
| I2C | Open Input Report (OIR): plain 8-byte read; one-byte page select, STOP, then a separate read | Block 0x64 to 0x67, default 0x64; settable by the host | Command I (core), command D (records) | OIR draft 0.1 in the repository |
| SPI | The same records as I2C: a select transaction, then a read transaction; mode 0, 1 MHz default | Chip select is the mailbox | Same as I2C | To define |
| UART | Text lines (? for the core, ?? for records) as in DESCRIPTOR.md; a binary option with COBS framing and CRC-8 | Point to point; none needed | As stated | To define |
| CAN | Classic CAN, one 8-byte page per frame, 29-bit identifiers | J1939-81 style address claim; the unique ID is the NAME | Multi-frame transfer | To define |
| 3.5 mm and digital I/O | Contact closure | None (Tier 0) | None | Adopted |

**Example, Sip-N-Puff to UNO Q.** The host library hands the application the same objects in every case: switches, analog channels and the description.

- **USB:** the UNO Q's Linux side sees a keyboard at once (Tier 1). The library reads the feature reports through hidraw for Tier 2.
- **I2C:** the UNO Q's microcontroller (STM32U585) checks 0x64 to 0x67, reads the core report, then the description, and passes the input to the Linux side over the board's MCU-to-Linux link.
- **SPI:** the same calls, with a chip-select pin in place of the address.

## The core input model

Every core input reduces to N logical switches plus a few analog values, all expressed as integers.

- **Standard actions:** the eight OIR actions (UP, DOWN, LEFT, RIGHT, SELECT, BACK, HOME, AUX), each defined by its USB HID usage in MAPPING.md. A host that knows only these works with every assistive device.
- **Logical switches:** proposed up to 16 per device. Chordasaurus's keys need 9 (dots 1 to 8 and space). The bundle gives each switch its default HID usage and a label, so a host can map it without knowing the device.
- **Analog channels:** 8-bit or 16-bit integers. Each channel declares its kind in the bundle: raw (a direct input such as breath pressure), relative (mouse counts), or absolute screen coordinates (with the screen width and height). It also declares signed or unsigned, minimum, maximum and update rate.
- **Phrases:** a phrase is a series of keystrokes, which are switch events mapped to keys. The Talker and Chordasaurus are hosts that build phrases and can send them up to another host as a keyboard or as Tier 2 key events.
- **Content files:** Talker phrase sets also export as Open Board Format (.obf and .obz) so other AAC apps can open them. OBF is a de facto file format, not a wire protocol.

### Configuration bundle (Tier 2)

The bundle is the DESCRIPTOR.md record list (type, length, value; unknown types skipped) with these records added.

| Record | Size | Content |
|---|---|---|
| Configuration ID (new) | 2 bytes | 0x4000 to 0x40FF standard profile, 0x4100 to 0x7FFF device-specific, 0x0000 reserved (IEEE 11073-20601 pattern; ranges as moved on Dec 19) |
| Unique ID (exists as 0x0A, becomes mandatory) | 8 bytes | 64-bit ID from the microcontroller's unique ID; the same value is the USB serial number |
| Switches (new) | 1 + 5 bytes per switch | Count N; for each switch the default HID usage page and usage ID (2 + 2 bytes), then a 1-byte label index |
| Analog channels (new) | 8 bytes per channel, 12 with screen size | Width (8 or 16), signed flag, kind (raw, relative, absolute screen), minimum, maximum, update rate; screen width and height for absolute |
| Keyboard layout (new) | 2 bytes | The layout the keycaps are printed for, for assistive keyboards |
| Existing records | as defined | Name, profiles, input methods, gesture labels, pointer, keys, feedback, interfaces, IDs, configuration hint |

## Wire rules for every interface

- **Byte order:** little-endian for every multi-byte integer, locked, with no flag, except messages sent for compliance with IEEE 11073-20601, which use its MDER encoding and so are big-endian. Bit 0 is the least significant bit, and bitmaps start at bit 0 of the first byte. This matches USB HID, the OIR draft, J1939 data fields, and the RP2350, MSPM0 and STM32 microcontrollers.
- **CRC-8:** polynomial 0x07, initial value 0 (the SMBus PEC), already used by OIR and DESCRIPTOR.md. Check value: the CRC of the ASCII string 123456789 is 0xF4. Proposed: start the CRC with the page or command byte the host asked for, so a reply from the wrong page fails the check.
- **CAN exception:** a classic CAN frame's 8 data bytes are full, so CAN's own CRC stands in for CRC-8 there.
- **Integers only:** no floating point on the wire.
- **Configuration packet:** one standardized packet on every protocol, little-endian, length still to be fixed. Plan: keep the primary configuration within one 32-byte I2C transfer (the classic Arduino AVR Wire buffer and the SMBus 2.0 block limit), so no protocol has to split it; anything longer goes in the optional records. Classic CAN (8-byte frames) and Bluetooth LE before MTU negotiation (20-byte payloads) still have to split it.

## Addressing: the unique ID is the identity, the address is a mailbox

As in J1939, a device is known by its 64-bit ID and its address may change. A host keeps a table from unique ID to address and refers to assistive devices by ID.

- **I2C:** block 0x64 to 0x67, default 0x64 (owner decision, Dec 4, 2026, in I2C-ADDRESSES.md). Up to four devices by hardware jumpers, or any legal address set by the host with the A command (unlock key, inverse, CRC-8; armed for 10 s after power-up or while the user holds an input). The device shows its address at power-up.
- **Automatic assignment on I2C (set and forget):** proposed, pending approval. An unassigned device answers at the default address 0x64 with its 64-bit unique ID and a CRC-8. The host sends the new address in a command that repeats that ID, so only the device with that ID takes it. The device stores the address in non-volatile memory and keeps it from then on, and the host keeps a lookup table from ID to address. This is the J1939 commanded-address idea carried over to I2C.
- **Collisions:** I2C arbitration is defined only between controllers. Targets that answer the same read at the same time are not arbitrated: the open-drain bus delivers the bitwise AND of their bytes, and no target notices. So the host detects it. The CRC-8 fails on about 255 of 256 collisions; when it passes, the ID read is either one device's real ID (assigned correctly) or matches no device (the command is ignored and the host retries). After a failed assignment, each unassigned device switches its target off for a delay derived from its unique ID before answering again, so the devices separate. Several timing methods based on serial numbers, from earlier work, are candidates; they will be written up, codified and tested only if the standard advances and dynamic IDs on I2C are approved. SMBus ARP instead has each target watch SDA while it sends and drop out when it loses a bit, which needs hardware support that CircuitPython's I2CTarget does not expose (to verify).
- **One at a time:** the alternative to dynamic IDs. A device gets its address before it joins a multi-device bus: it is plugged in alone, given its address (A command or identify-by-pressing), and keeps it. In systems that mix SPI, USB, UART and CAN this may be the better choice.
- **CAN:** J1939-81 style address claim with the unique ID as the NAME; the lower NAME keeps the address. CAN shares the address problem with I2C, so both use one scheme: the same unique ID, the same commanded-address idea and the same one-at-a-time fallback.
- **USB:** the host's enumeration assigns the address. The serial-number string is the unique ID, so two Sip-N-Puffs on one hub for the Rubber Chicken Challenge stay apart (udev rules by serial number).
- **SPI and UART:** chip select is the mailbox on SPI; UART is point to point.

## I2C bus electrical

Follow the existing Qwiic and STEMMA QT practice from Adafruit and SparkFun rather than invent a rule.

- **Connector and speed:** JST-SH 4-pin (GND, 3.3 V, SDA, SCL), 3.3 V logic, 100 kHz default.
- **Pull-ups:** every assistive device installs its pull-ups as-is (Adafruit typically uses 10 kΩ), on a cut jumper or solder bridge so they are easy to remove if needed. At 3.3 V the combined pull-up must stay above about 970 Ω (the I2C specification's 3 mA sink current at 0.4 V), so ten 10 kΩ boards on one bus is the limit, and ten assistive devices on one bus is plenty. For 100 kHz rise time the combined value must also stay below about 11.8 kΩ at 100 pF of bus capacitance, 5.9 kΩ at 200 pF, or 2.95 kΩ at 400 pF, so one 10 kΩ board alone suits only short cables.
- **Decision:** OIR-I2C.md section 3 (a device adds no pull-ups) changes to match: install as-is, removable.

## Host side

### HID keyboards send key positions

A USB HID keyboard reports usage IDs, which name key positions as labelled on a US layout. The host's layout setting turns positions into characters. The HID descriptor has a country-code byte, but keyboards usually send 0. So an assistive keyboard plugged into a host set to another layout types the wrong characters, and its user may have to relearn it.

- **Proposed rule:** an assistive keyboard follows this standard too. Its Tier 2 bundle declares its layout and key labels, so our hosts map each key by meaning.
- **Plain HID keyboards** stay Tier 1. The host maps them with a layout the user chooses.
- **Upstream:** when our host types phrases into a PC as a keyboard, it needs the PC's layout as a setting.

### Chordasaurus and braille, re-evaluated

Chordasaurus is a host. Its own chord keys are a core input of 9 logical switches. It translates chords itself and sends keystrokes upstream as a HID keyboard by default. The HID Braille page (0x41) becomes an optional upstream profile for screen-reader users: VoiceOver then does the translation, but only while VoiceOver is running, and a keys-only descriptor with no braille cells still needs a test. NVDA and BRLTTY also implement HID braille, as far as we know (to verify).

### HID Assistive Control usage

The HID Usage Tables list Generic Desktop usage 0x10, Assistive Control. It is a candidate for the top-level collection of a Tier 2 device's vendor interface, so that operating systems could recognise an assistive device. Its definition in HUT 1.7 still has to be read (to review).

## Formal and de facto standards

The standards we checked, with their status on Dec 11, 2026.

| Standard | Status | What it is | Use to us |
|---|---|---|---|
| USB HID Usage Tables 1.7 | Current | Usage pages and IDs | Baseline meaning for every action and key |
| HID over I2C 1.0 (Microsoft) | Current, Windows 8 and later | HID reports on I2C plus an interrupt line | Only for a device that sits inside a PC or single-board computer |
| HID over SPI 1.0 (Microsoft) | Current, Windows 11 | HID on SPI; no CRC | Reference for our SPI framing |
| HID over GATT 1.0 | Current | HID over Bluetooth LE | Wireless devices |
| IEEE Std 11073-20601-2026 | Current (published Nov 13, 2026; revises the 2019 edition, which ISO/IEEE 11073-20601:2022 adopted) | Personal health device exchange protocol | Configuration negotiation pattern adopted; our reference edition |
| ISO/IEEE 11073-10471:2024 | Current, edition 2 | Activity hub for binary sensors | Reference only |
| SAE J1939-81 | Current | CAN network management: 64-bit NAME, address claim | CAN addressing model |
| SMBus 3.1 ARP; MIPI I3C dynamic addressing | Current | Dynamic I2C address assignment | Model for later automatic assignment |
| ISO/IEC 24752 parts 1 to 6 (Universal Remote Console) | All withdrawn, 2019 to 2021 | XML target and socket descriptions | None; do not cite as current |
| ISO 9999:2022, edition 7 | Published, to be revised; ISO/AWI 9999 in development | Classification of assistive products | Grant and catalogue wording only |
| Open Board Format | De facto, from CoughDrop | AAC board files | Phrase-set export |
| 3.5 mm switch jack | De facto convention | Normally-open contact, tip to sleeve | Tier 0 |

## Gotchas

These are hardware or host problems. The standard notes them; it does not solve them.

- **Clock stretching:** OIR says a device should not stretch more than 1 ms. Bench lesson: a device that stretched 5 to 15 ms per read cut a game from about 40 to about 22 frames per second. Raspberry Pi's BCM283x I2C controller has a widely reported clock-stretching bug, so the device must have its report ready before the host asks.
- **Closures:** sources that are logically equivalent can be physically very different. An opto-MOSFET is isolated and works either way round; an open-drain output needs a shared ground and the right polarity.
- **Pull-up stacking:** see I2C bus electrical.
- **UNO Q USB:** the UNO Q has one USB-C port, so a camera plus an assistive device needs a hub.
- **CircuitPython I2CTarget:** after changing the address, hard-reset the device (bench, Dec 4: after soft reloads the cap answered at 0x66). Repeated-start reads hit an RP2 I2CTarget bug (adafruit/circuitpython issue 9232, not re-checked). Automatic assignment moves a device without a reset, so it must re-create the I2CTarget cleanly (deinit, then a new object) and be tested on hardware.
- **Classic CAN:** no room for CRC-8 in an 8-byte page.
- **Keyboard layout:** a layout mismatch on any host garbles typed text.

**STOP between write and read.** With one controller per bus the risk is zero. With two, a page select from the second controller can land in the gap and the first controller reads the wrong page. The what-if below assumes the first controller polls at 50 Hz.

| Second controller's writes | Gap | Wrong-page reads | Per hour | Undetected with page-seeded CRC-8 |
|---|---|---|---|---|
| 20 per second | 20 µs | 0.04 % | 72 | about 0.3 |
| 20 per second | 100 µs | 0.2 % | 360 | about 1.4 |
| 100 per second | 100 µs | 1.0 % | 1,791 | about 7 |
| 100 per second | 500 µs | 4.9 % | 8,779 | about 34 |

## To be reviewed

1. **Events:** how a host reads events (pop-on-read queue, or the held and pressed latches in the OIR core). Come back to.
2. **STOP gap:** confirm that it is a host rule (one controller per bus) and adopt the page-seeded CRC-8.
3. **Commands:** R, Z and C, and also I, A, D and U, need their meaning, acknowledgement and scope (common or device) evaluated.
4. **Page letters:** proposal: keep ASCII letters, upper case for common pages, lower case for device pages, and write them as characters in the spec. Draft 1 used A for an analog page, which clashes with OIR's A (set address), so analog values move to V. That I is 0x49 (the Seesaw address) and A is 0x41 (the Braille page) is only a coincidence.
5. **Configuration packet:** one standardized configuration packet, locked to little-endian, length still to be decided. Reserve the largest single I2C message we can count on (proposed 32 bytes) and fit the primary configuration in it, on every protocol.
6. **Pull-ups:** decided: pull-ups installed as-is and easy to remove; ten devices per bus is the limit. OIR-I2C.md section 3 still to be changed to match.
7. **Switches beyond the eight actions:** how many, and where in the OIR report (bytes 13 and 14 hold device diagnostics today).
8. **Configuration ID and unique ID:** as records, or inside the 16-byte core.
9. **CRC on CAN.**
10. **Assistive Control usage (0x10):** read its HUT 1.7 definition.
11. **Braille:** test a keys-only HID braille descriptor on VoiceOver; check NVDA and BRLTTY.
12. **Framing:** SPI and UART details; CAN identifiers.
13. **Address pool:** the decided block has four addresses (0x64 to 0x67), but up to ten devices may share a bus. With 0x64 kept for unassigned devices, the host needs a fixed list of further addresses to hand out, because I2C-ADDRESSES.md section 4 forbids hosts probing outside the block.
14. **Address assignment (I2C and CAN):** deferred. Several options based on serial numbers exist from earlier work; they will be elaborated, codified and tested if the standard goes further in adoption and dynamic IDs on I2C are approved. Decide then between dynamic assignment and one-at-a-time setup before a device joins a multi-device system; the latter may suit systems that mix SPI, USB, UART and CAN. CAN and I2C share the problem, so one scheme covers both. The assign command's format (unlock key, unique ID, new address, CRC-8) is open too.
15. **Draft 1 against the repository:** draft 1's register sketch (pages I, E and A at 0x42) is replaced by OIR draft 0.1 (0x64, core report). The decisions here still need to go into the repository as draft 0.2.

## Orphan concepts left for later review

- **Phrase shelf:** draft 1 used the term (export one Talker phrase shelf as .obz) without defining it.
- **OBF button IDs as Watch phrase IDs:** from draft 1; replaced by phrases as keystrokes.
- **Seesaw and Qw/ST Pad emulation:** compatibility candidates in INTERFACES.md sections 6 and 6b.
- **MSPM0 on Seesaw:** the MSPM0 is an I/O expander inside the Talker, not an assistive device, so it can stay on Seesaw.

## Deliverables if we go ahead

- [ ] Move this draft's decisions into the repository as draft 0.2 (INTERFACES, OIR-I2C, DESCRIPTOR, I2C-ADDRESSES)
- [ ] Add the configuration ID, switch, analog channel and layout records; make the unique ID mandatory
- [ ] Move the Sip-N-Puff to OIR version 2 at 0x64, with its unique ID as the USB serial number
- [ ] Host library with one API: CircuitPython (Talker, badge, UNO Q microcontroller) and Python with hidraw (UNO Q Linux side)
- [ ] Conformance checks on the HIL tester: CRC, byte order, record lengths, address change
- [ ] Define the SPI, UART and CAN framing
- [ ] Export one Talker phrase set as .obz and test-import it in an OBF app

## History

Each round of notes and decisions, oldest first. The same rounds are the commits of docs/communication-standards-review.md in the repository.

- **Dec 4, 2026:** the I2C address block 0x64 to 0x67, default 0x64, decided by the owner (I2C-ADDRESSES.md).
- **Dec 6, 2026, draft 1:** survey of device-to-host, accessory-bus and formal standards; a register sketch at 0x42 (ID, Events and Analog pages) generalised from the Sip-N-Puff target protocol.
- **Dec 9, 2026:** moved to Google Docs and opened for comments.
- **Dec 11, 2026, review of draft 1:** corrections: IEEE 11073 does define a wire protocol (for health devices); OBF is de facto, not formal; every part of ISO/IEC 24752 is withdrawn; microcontrollers lack a ready-made HID-over-I2C host stack rather than being unable to read it; the eye and head tracker page 0x12 is confirmed.
- **Dec 11, 2026, draft 2:** one umbrella over USB, Bluetooth LE, I2C, SPI, UART and CAN; the IEEE 11073-20601 configuration pattern adopted; three roles (assistive device, host, tester); every core input is N logical switches plus analog integers; phrases are keystrokes, and the Talker and Chordasaurus are hosts; little-endian locked; CRC-8 on every record; a mandatory 64-bit unique ID; the decided block 0x64 to 0x67 replaces 0x42; contact closures carry no identity; assistive keyboards follow the standard; the Braille page becomes an optional upstream profile.
- **Dec 11, 2026, decisions round 2:** a standardized configuration packet, little-endian, length to be decided, aiming at one 32-byte I2C transfer; pull-ups installed as-is and easy to remove, ten devices per bus; set-and-forget automatic I2C assignment by unique ID proposed; I2C targets are not arbitrated, so the host detects collisions by CRC.
- **Dec 11, 2026, decisions round 3:** dynamic I2C IDs pending approval, with the serial-number timing methods deferred until then; one-at-a-time setup added as the alternative; CAN and I2C share the address problem and one scheme.
- **Dec 11, 2026:** this document and its revision history added to the Standards-For-Assistive-Devices repository (docs/communication-standards-review.md).
- **Dec 15, 2026:** the owner's HID standard (standards/HID-BASIS.md) supersedes this review. Decisions that add to it are carried into draft 0.2; the rest are listed under "Superseded by the Dec 15 HID standard" at the top.
- **Dec 17, 2026:** the braille display work merged in: text terminals, black box and optional parts, mouse or joystick, events wired first, records 0x0E and 0x0F, OIR flag bit 6 and `T`. Listed under "Added from the braille display work" at the top.
- **Dec 17, 2026:** the slider input work merged in: Slider and Dial usages, three presentations by setting, actions from zones, calibration on the device, composition across devices and the 3.5 mm switch input, synthetic traces on the tester. Listed under "Added from the slider input work" at the top.
- **Dec 19, 2026:** checked against IEEE Std 11073-20601-2026, now the reference edition. Configuration ID ranges confirmed; our standard profiles moved to 0x4000–0x40FF and device-specific IDs to 0x4100–0x7FFF, because 11073 gives 0x0001–0x3FFF to its device specializations; 0x0000 reserved; the unique ID is not an EUI-64 System-Id; the configuration-changed and configuration-rejected release pattern borrowed for mode switches. Byte order is under review.

## Sources

Pages opened Dec 6 and Dec 11, 2026, plus the Standards-For-Assistive-Devices repository (OIR-I2C.md, I2C-ADDRESSES.md, DESCRIPTOR.md, INTERFACES.md, MAPPING.md) and the Badgeware_Tufty bench notes.

- [USB-IF HID page](https://usb.org/hid): HUT 1.7 current; HUTRR 118 and 119 approved
- [Apple: Braille HID reference for connecting to Apple platforms](https://developer.apple.com/documentation/accessibility/braille-hid-reference-for-connecting-to-apple-platforms)
- [Microsoft: HID over I2C architecture](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/architecture-and-overview)
- [Microsoft: HID transports (HID over SPI, Windows 11)](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/hid-transports)
- [Microsoft: HID over SPI error handling (no CRC)](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/error-handling-for-spi)
- [Bluetooth SIG: HID over GATT Profile 1.0](https://www.bluetooth.com/specifications/specs/hid-over-gatt-profile-1-0/)
- IEEE Std 11073-20601-2026, Health Informatics, Device Interoperability, Part 20601: Optimized Exchange Protocol (IEEE, Nov 13, 2026): licensed copy read Dec 19, 2026, clauses 1.3, 7.4.3, 8.7, 8.8, 8.10.3, Table 3, A.8, F.3 and Annex L
- [ISO/IEEE 11073-20601:2022](https://www.iso.org/standard/84781.html): the ISO adoption of the 2019 IEEE edition
- [ISO/IEEE 11073-10471:2024](https://www.iso.org/standard/88165.html)
- [Vector: J1939 address claim and NAME arbitration](https://elearning.vector.com/mod/page/view.php?id=426)
- [Linux kernel: J1939 documentation](https://www.kernel.org/doc/html/v6.11/networking/j1939.html)
- [ISO/IEC 24752-1:2014 (withdrawn)](https://www.iso.org/standard/60821.html)
- [ISO/IEC 24752-4:2014 (withdrawn)](https://www.iso.org/standard/60822.html)
- [ISO/IEC 24752-3:2008 (withdrawn)](https://www.iso.org/standard/42311.html)
- [ISO 9999:2022](https://www.iso.org/standard/72464.html)
- [Origin Instruments: Tapio specifications](https://www.orin.com/access/tapio/tapiospecs.html)
- [Adafruit: Introducing STEMMA QT](https://learn.adafruit.com/introducing-adafruit-stemma-qt?view=all)
- [Adafruit: Working with I2C devices](https://learn.adafruit.com/working-with-i2c-devices)
- [CoughDrop: Unlocking AAC board files](https://blog.mycoughdrop.com/unlocking-board-files)

## Revision history

Each revision of this document, oldest first: what changed and why. Add a row with every change.

| Date | What changed | Why |
|---|---|---|
| Dec 6, 2026 | Draft 1: survey of device-to-host, accessory-bus and formal standards, with a register sketch at 0x42 | First review of standards for the assistive device ecosystem |
| Dec 9, 2026 | Moved to Google Docs and opened for comments | Outside review |
| Dec 11, 2026 | Draft 2 and decision rounds 2 and 3; History section added; copied to the repository as docs/communication-standards-review.md | Owner review of draft 1 |
| Dec 15, 2026 | Unreviewed label, superseded-in-part status note, the "Carried into the standard" and "Superseded by the Dec 15 HID standard" tables, the still-open note and the Dec 15 History entry (draft-0.2 branch) | Owner decided the HID standard (HID-BASIS.md) supersedes this review |
| Dec 17, 2026 | Google Doc and Claude Doc copies brought up to date with the repository's draft-0.2 version of the review; this revision history added to every copy | Keep the shared copies current for commenters; owner asked for revisions to be tracked at the end of every document |
| Dec 17, 2026 | "Added from the braille display work (Dec 15 to 17)" table and a Dec 17 History entry; the matching changes in HID-BASIS.md, DESCRIPTOR.md and OIR-I2C.md | Owner asked for the braille display chat's insights to be merged into the standards document and effort |
| Dec 17, 2026 | "Added from the slider input work (Dec 16 to 17)" table and a Dec 17 History entry; the matching changes in HID-BASIS.md, MAPPING.md, DESCRIPTOR.md, OIR-I2C.md and docs/device-inventory.md | Owner asked for the slider chat's insights to be merged into the standards document and effort |
| Dec 19, 2026 | 11073 passages corrected against IEEE Std 11073-20601-2026: edition and source entry, standard-range allocation, configuration ID block 0x4000–0x40FF for our standard profiles, 0x0000 reserved, EUI-64 note, configuration change borrowed, byte-order note; History entry; matching changes in HID-BASIS.md §3 and open point 5, DESCRIPTOR.md records 0x0A and 0x0C | Owner bought the 2026 edition as the reference and asked for the review's findings to be applied |
| Dec 19, 2026 | Review label renamed to "Unreviewed ADHD Brain Dump post AI assistant pass" in every labelled file of the repository, and in the Google Doc and Claude Doc copies | Owner: "ADHD slop" has an existing meaning that does not match the intent of the label |
| Dec 19, 2026 | Goal (Google Doc and Claude Doc copies): the Sip-N-Puff as a multi-use device that is a HID keyboard or a HID mouse by its configuration file; expansion by configuration as the backward-compatibility rule, with separate devices where it does not fit; configuration in human-readable text files. HID-BASIS.md §1 rules 9 and 10 added to match | Owner set out how multi-use devices identify themselves and how devices are configured |
| Dec 19, 2026 | CircuitPython cited for text-file configuration (the CIRCUITPY USB drive and settings.toml) in the Google Doc and Claude Doc copies; matching links in HID-BASIS.md §1 rule 10 | Owner asked for a reference to CircuitPython |
| Dec 19, 2026 | Google Doc and Claude Doc copies: the CIRCUITPY drive and settings.toml detail in the Goal's configuration point moved into a footnote | Owner: too much detail in the configuration point |
| Dec 19, 2026 | I2C interrupt: every I2C device drives an interrupt pin on a 5-pin ESLOV connector beside its Qwiic port, not required for compliance (polling over Qwiic stays compliant); HID-BASIS.md §6 and open point 3, OIR-I2C.md §1 and §3, INTERFACES.md §5 and §7b; the same in the Google Doc and Claude Doc copies | Owner: the interrupt saves the host from polling every device, while Qwiic-only hosts such as the badge keep working; our own devices move to the two connectors in a later revision, after review (no boards changed yet) |
| Dec 19, 2026 | Speech units: proposed that they identify as a serial text device (USB CDC-ACM or UART, one spoken UTF-8 line at a time; I2C via `T`), named as speech units by `?`, `??` and record 0x0E; HID-BASIS.md §4 and INTERFACES.md §7; the same in the Google Doc and Claude Doc copies | Owner proposed a serial text identity for speech units, which have no HID class |
| Dec 19, 2026 | I2C logic: proposed that compliant devices use 3.3 V logic and should be 5 V tolerant where possible, with the AN10441 MOSFET level shifter (BSS138) as the cheapest accepted circuit; HID-BASIS.md §6 and open point 3, OIR-I2C.md §3; the same in the Google Doc and Claude Doc copies, the circuit in a footnote | Owner: modern electronics is 3.3 V and 5 V logic is not worth the cost, but a device must not be destroyed by a 5 V host |
| Dec 19, 2026 | Discussion: two points, speech units and screen readers (the HID Braille page 0x41 as a model for a possible speech page; to be understood before committing) and what this proposal is (a lot of work; we know protocols, not all of USB; corrections welcome), in the Google Doc and Claude Doc copies; three sources; HID-BASIS.md open point 18 | Owner: speech units have no HID class; look at screen readers before committing; put these thoughts in the Discussion |
| Dec 19, 2026 | Speech units, Google Doc and Claude Doc copies: the sentence in "Carrying it to other transports" cut to "Speech units have no HID class."; the serial text device proposal moved into the Discussion point on speech units and screen readers, with the braille-page usage IDs (0x06, 0x07) and a footnote of references; one source (Freedom Scientific) | Owner: keep only the no-HID-class statement there and discuss the serial text device in the Discussion with the references found |
| Dec 19, 2026 | Discussion, "What this is" (Google Doc and Claude Doc copies): the closing sentence opened up to "Input is welcome from everyone, especially USB, HID and protocol experts." | Owner: welcome input from all, not only corrections from specialists |
| Dec 19, 2026 | Byte order settled: little-endian locked for everything except messages for compliance with IEEE 11073-20601, which use MDER's big-endian order; "under review" removed; the Byte order point and the decisions table row say so; HID-BASIS.md §5 | Owner decided (option A): HID and our own records stay little-endian; 11073 compliance messages follow 11073 |
| Dec 19, 2026 | Google Doc and Claude Doc copies: footnotes on our own devices at their first mention (20 devices), each with a short description; the eight with public repositories (SipNPuff, T-Rex_Talker, Badgeware_Tufty, bunnyfeedingfrenzy, Chordasaurus, Uno-Q-Eye-Tracking, MSPM0_Seesaw, MakeGoodPowerChair) linked; a note above Sources that the others may become public later | Owner: readers need to know what our devices are; link the public repositories and say the unlisted ones may become public later (not finished, licensing restrictions) |
| Dec 19, 2026 | The tester's repository reference changed from Magic-HIL to Magic-Debugging-Device; matching change in docs/device-inventory.md | Owner: the repository takes the device's name, Magic Debugging Device |
| Dec 19, 2026 | Autofire device removed (Roles table; the shared docs also drop its examples-row mention and footnote). The slider device is now the Slider Board, public repository mkadie/SliderBoard: working hardware, not yet reconfigured for special needs, useful for testing and learning as it is; docs/device-inventory.md row updated | Owner: the autofire device has had only initial investigation, not a build; the throttle board was just pushed as the Slider Board |
