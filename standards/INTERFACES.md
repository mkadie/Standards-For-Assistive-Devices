> **Reviewed by the author on 2026-12-20** ([Revision history](#revision-history)). A review may or may not have been sufficient.

# The interfaces — draft 0.2

*How assistive devices **connect**. Part of the [Assistive Device Communication Standards for Interoperability](../README.md).
Licence: CC BY-SA 4.0
([LICENSE.md](../LICENSE.md)).*

**Companion documents:**

* [MAPPING.md](MAPPING.md) says **what** travels over every interface listed here:
  * the eight standard actions;
  * the pointer;
  * typed keys.

  It uses USB HID usages as the baseline. Each section below only says how that mapping
  is carried.
* [OIR-I2C.md](OIR-I2C.md) is the detailed wire format of the I2C interface (§5).

## 1. Rules for every interface

* **Same meaning everywhere.** Actions, directions and keys follow MAPPING.md. A device
  that offers several interfaces sends the same action on each.
* **The mapping lives on the device.** The device decides which body movement produces
  which action, and the user can configure that on the device. The host only maps
  actions to its own controls, once.
* **Fail safe.** If the device is absent, unpowered or frozen, the host carries on with
  its own controls. An unpowered device must not hold a bus or a line in a pressed state.
* **No press lost, none invented.** A short press between two polls is still delivered
  (latched). A device never repeats a press on its own unless the user configured
  auto-repeat.
* **Power isolation.** A device with its own supply never connects that supply to the
  host's. Switch outputs are dry contacts: opto-isolated or open-drain.
* **Security** *(proposed, Dec 25)*. Optional and recommended ([SECURITY.md](SECURITY.md)).
  Wired interfaces need none of their own. A radio or network interface MUST pair and
  encrypt, or not carry commands or changes.
* **Describe yourself.** Every interface that can answer (I2C, USB / Bluetooth HID,
  serial) carries the device description: its HID report descriptor (the main
  description, [HID-BASIS.md](HID-BASIS.md)), the 16-byte core, and SHOULD carry the full
  list of records. Hosts match devices by capability, never by name
  ([DESCRIPTOR.md](DESCRIPTOR.md), proposed).
* **Latency.** From the user's action to the host seeing it: ≤ 50 ms recommended. Each
  interface states its own budget. *(A design number, not yet measured on our devices; may
  require further review.)*

## 2. USB HID (wired)

| | |
|---|---|
| connector | USB-C (preferred) or Micro-B on the device |
| class | HID: keyboard (boot protocol), mouse, gamepad, consumer control; a composite device is fine |
| mapping | MAPPING.md §2–§3, directly. Actions use the keyboard usages by default |
| identity | a VID/PID. Open-source projects can use pid.codes (VID 0x1209). Borrowed dev-board IDs are for prototypes only |
| status | **existing standard, adopted.** The SipNPuff mouse mode uses it |
| restrictions | the USB-IF owns the specifications and logos. Patent licences for USB come with the USB Adopters Agreement (see docs/ip-notes.md) |

## 3. Bluetooth HID (wireless)

| | |
|---|---|
| profile | HID over GATT (BLE), or classic Bluetooth HID |
| mapping | the same as USB HID |
| status | **existing standard, adopted; off by default** on our devices (Chordasaurus has it) *(author, Dec 20)* |
| restrictions | selling a product that uses Bluetooth needs Bluetooth SIG qualification and membership *(current terms and fees: may require further review)* |
| security | level S2 ([SECURITY.md](SECURITY.md) §3): pair with a code where the device can, and encrypt *(proposed, Dec 25)* |

## 4. 3.5 mm switch jack (and the Xbox Adaptive Controller)

| | |
|---|---|
| connector | 3.5 mm jack. Mono (TS): one switch, tip = switch, sleeve = common / ground ([Adafruit's guide to DIY adaptive game controllers](https://learn.adafruit.com/diy-adaptive-game-controllers?view=all) states this for the XAC's ports: only tip and sleeve are used, and a press connects them). Stereo (TRS): two switches, tip and ring. Standard headphone splitters do not separate switches |
| signal | a **dry contact**, normally open, closed while active. The host supplies the voltage; the XAC reads a pin at about 1.8 V (Adafruit's guide to DIY adaptive game controllers; [../docs/related-standards.md](../docs/related-standards.md), Sources). A device must never drive a voltage into the jack |
| timing | a momentary closure of 30–100 ms for a press (SipNPuff default 50 ms); held for as long as a held action lasts |
| mapping | **one action per switch**, chosen in configuration (MAPPING.md §5 defaults: switch 1 = SELECT, switch 2 = BACK or RIGHT). On the **XAC**, each jack is one gamepad input (A, B, X, Y, d-pad, …), so the jack follows the gamepad column of MAPPING.md §5 |
| status | **existing de facto standard, adopted.** The SipNPuff has two opto outputs |
| notes | A switch output SHOULD be opto-isolated where possible. A switch on a 3.5 mm jack is an established way to connect assistive switches. A device meant to plug into an XAC or a similar hub should have that connection reviewed separately; that is outside this standard |

## 5. I2C — the Open Input Report (OIR)

| | |
|---|---|
| connector | Qwiic / STEMMA QT / Qw/ST (4-pin JST-SH: GND, 3V3, SDA, SCL) for polling, plus an optional but encouraged 5-pin JST-SH, keyed, in the ESLOV pin order at 3.3 V (3V3, INT, SCL, SDA, GND) with the interrupt *(draft 0.2, HID-BASIS.md §6)*. Hosts scan the block and rescan on wake and when a device drops off *(proposed)* |
| transport | the host is the I2C controller; the device is a target in the block 0x64–0x67, default 0x64, also settable by command ([I2C-ADDRESSES.md](I2C-ADDRESSES.md)); 100 kHz |
| mapping | the 8 action bits, X/Y and HID key events, exactly as MAPPING.md |
| wire format | **[OIR-I2C.md](OIR-I2C.md)** |
| status | **our draft.** The SipNPuff speaks report version 1 today |
| why it exists | many affordable hosts (badges, microcontroller boards, toys) have a Qwiic port but no USB host |

## 6. I2C — Adafruit Seesaw gamepad (compatibility candidate)

| | |
|---|---|
| what | the Seesaw register protocol, as used by the Adafruit Mini I2C Gamepad (0x50: 2-axis stick + 6 buttons). Drivers exist for Arduino, CircuitPython and Linux |
| mapping | stick = pointer. Buttons follow MAPPING.md §5 by position *(pin assignment: may require further review)* |
| status | **candidate**: an OIR device could also answer as a Seesaw gamepad, so existing drivers work unmodified (issue #1) |

## 6b. I2C — Pimoroni Qw/ST Pad (compatibility candidate)

| | |
|---|---|
| what | the gamepad in Pimoroni's Badgeware STEM kit: a TCA9555 I/O expander at 0x21 / 0x23 / 0x25 / 0x27 with d-pad, A / B / X / Y and + / −. Badgeware's own docs teach games to read it, so it is the input device Badgeware apps already support |
| mapping | U / D / L / R = UP / DOWN / LEFT / RIGHT; the action buttons follow MAPPING.md §5 by position *(positions on a pad: may require further review)*; + = HOME *(proposed)*, − = BACK *(proposed)* |
| status | **candidate**: an OIR device MAY also answer as a Qw/ST Pad, by emulating the TCA9555 registers the driver uses (configuration, polarity, output; a 2-byte read of the input port). Then Badgeware games that support the pad work unmodified. The report is in [../docs/related-standards.md](../docs/related-standards.md), "Badgeware" |

## 7. Serial / UART (to define)

| | |
|---|---|
| what | text or binary messages on a UART. Examples: the SipNPuff's serial command relay, and the UART speech interface of Esp32_p4_TTS (an *output* to an AAC voice) |
| lines (draft 0.2) | `?` core description, `??` description records, `H?` HID descriptor, `G <id>` input report, `O <id> <hex>` output report, unsolicited `R <id> <hex>`; every reply ends with its CRC-8 in hex ([HID-BASIS.md](HID-BASIS.md) §5) |
| speech units | *proposed (author, Dec 19):* a speech unit identifies as a serial text device (USB CDC-ACM or UART) that speaks each UTF-8 line it receives; `?` / `??` say it is a speech unit ([HID-BASIS.md](HID-BASIS.md) §4) |
| status | **draft 0.2**; a binary option (COBS framing) is still open |

## 7b. I2C — HID over I2C (hosts with an operating system)

| | |
|---|---|
| what | Microsoft's HID over I2C 1.0 (Linux `i2c-hid`): the same HID descriptor and reports as USB, on I2C |
| needs | an interrupt line, which Qwiic / STEMMA QT lacks; our devices may carry it on an optional 5-pin connector in the ESLOV pin order (HID-BASIS.md §6). The host also has to be told the device's address, HID descriptor register and interrupt in a devicetree or ACPI table, so it does not discover a plugged-in device by itself |
| status | **existing standard.** An option for OS hosts in draft 0.2 (UNO Q Linux side, braille display kit). *Proposed Dec 19 as the one way to carry HID descriptors and reports on I2C; Microsoft has put version 1.0 under its Community Promise (HID-BASIS.md §8, open point 26).* Small hosts that poll use the OIR core report (§5) |
| library | [USB_All_Transports](https://github.com/mkadie/USB_All_Transports), host and device, for Python, MicroPython and CircuitPython; alpha version of its first transport layer, untested on real hardware; hardware testing will happen in early January 2027 |

## 7c. SPI and CAN (to define)

| | |
|---|---|
| SPI | *open for discussion (author, Dec 20):* in principle the same ways as I2C. Earlier sketch: the OIR command set as a select transaction, then a read transaction; mode 0, 1 MHz default. HID over SPI (Microsoft, Windows 11) is the reference for OS hosts. *Our pledge: if an intellectual-property problem turns up with HID over SPI, an interface board takes SPI to USB or I2C (HID-BASIS.md §8, open point 26)* |
| CAN | *open for discussion (author, Dec 20):* in principle the same way as I2C; options are CAN XL (frames of up to 2,048 bytes), a start and stop scheme over several frames, or the data length with "message x of N" (HID-BASIS.md §1 rule 4 and §8 point 8). Earlier sketch: classic CAN, HID reports and the description in 8-byte pages, 29-bit identifiers; address claim as SAE J1939-81 with the unique ID as the NAME; the frame's own CRC stands in for CRC-8 |
| status | **to define** (HID-BASIS.md §1 rule 4, from the Dec 11 review) |

## 8. Restricted interfaces — mapping listed, protocol not ours to implement

Some interfaces are closed:

* **Console controller protocols.** Xbox and PlayStation use licensed authentication;
    Xbox has blocked unlicensed USB accessories since late 2023 (press sources in
  [../docs/ip-notes.md](../docs/ip-notes.md)).
* **Platform-private APIs.**

Their **mappings are still listed** in MAPPING.md §5 (labels, positions, XInput codes),
because users, adapters and licensed products need them. These standards reach them
through open routes:

* the **XAC jacks** (§4), which are made for third-party switches;
* **USB HID** on platforms that accept it;
* or a **licensed** adapter.

Re-implementing a closed protocol is outside these standards.

*(author, Dec 20)* We are fine to use the Xbox Adaptive Controller's accessibility ports in
this circumstance. An assistive device for Xbox that wants to move to USB may need to
consider licensing.

## 9. Status summary

| interface | standard | status |
|---|---|---|
| USB HID | USB-IF | adopted |
| Bluetooth HID | Bluetooth SIG | adopted; off by default |
| 3.5 mm switch / XAC | de facto / Microsoft (host) | adopted |
| I2C OIR | **ours** | draft 0.2 |
| I2C HID over I2C | Microsoft | option for OS hosts; proposed for all HID data on I2C |
| I2C Seesaw | Adafruit | candidate |
| I2C Qw/ST Pad (TCA9555) | Pimoroni | candidate |
| Serial / UART | **ours** | draft 0.2 |
| SPI, CAN | **ours** | to define |
| Console protocols | closed | mapping only |

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-25 | Security: a rule for every interface, and a row for Bluetooth. *Not yet reviewed by the author* | The author asked for optional, recommended security through the whole chain, with a way back in |
| 2026-12-25 | §7b links to the USB_All_Transports library. *Not yet reviewed by the author* | The author asked for links both ways |
| 2026-12-20 | The name of the standards is now "Assistive Device Communication Standards for Interoperability" (was "Assistive Device Communication Standards") | The author, Dec 20 |
| 2026-12-20 | Section 4: the tip-to-sleeve, normally-open wiring is cited to Adafruit's guide to DIY adaptive game controllers, with a link | The author accepted the guide as the source (Dec 20) |
| 2026-12-20 | Reviewed by the author. Bluetooth HID is "adopted; off by default" (was "to adopt"). The Seesaw gamepad stays a compatibility candidate. Sources pointed to for the XAC's 1.8 V pin (confirmed in Adafruit's guide) and for the Xbox change of late 2023. The author's note on the Xbox Adaptive Controller's ports and on licensing for USB. Section numbers left as they are. Four unchecked items tagged | The author's rulings in the review |
| 2026-12-20 | Section 5: the keyed 5-pin connector at 3.3 V. Section 7c: SPI and CAN open for discussion | The author's rulings of Dec 20 |
| 2026-12-19 | Draft 0.2: serial lines, speech units, HID over I2C proposed for all HID data on I2C | The author's review answers of Dec 19 |

A review may or may not have been sufficient. Parts that may require further review are
marked where they stand.
