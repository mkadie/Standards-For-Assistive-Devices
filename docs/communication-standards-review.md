# **Assistive device communication standards: review and recommendation**

Dec 6, 2026 · @T-Rex

## **Bottom line**

No formal standard covers how assistive devices talk to each other, so adopt the standards that exist at each edge and define one small common protocol only for your own I2C accessory bus.

* **To a host (PC, phone, tablet, console):** standard HID only, no custom host protocol. Keyboard/Consumer usages for AAC and switch actions, the Braille page (0x41) for Chordasaurus, gamepad buttons where XAC-style use matters.
* **To switch-adapted gear:** the 3.5 mm mono jack, tip-to-sleeve contact closure. It is a convention, not a standard, but every switch interface, the Xbox Adaptive Controller and the Sony Access controller accept it.
* **Between your own devices:** Qwiic/STEMMA QT wiring plus one shared register convention, generalized from the Sip-N-Puff target protocol you already have working (common ID page, common event page, device pages after). Keep the MSPM0 on Seesaw.
* **Phrase and board content:** export the Talker phrase sets as Open Board Format (.obf/.obz) so other AAC apps can open them.
* **Formal accessibility standards:** none to implement. ISO/IEC 24752 (Universal Remote Console) is withdrawn; ISO 9999 is a classification, useful only for grant and catalogue wording.

## **Device-to-host standards**

USB HID is the one real interop standard here: every OS accessibility stack consumes it with no driver, and it now has pages written for assistive hardware.

| Standard | What it covers | Who consumes it | Fit for your devices |
| :---- | :---- | :---- | :---- |
| [USB HID Usage Tables](https://usb.org/hid) (current release 1.7) | Usage pages for keyboard, consumer, gamepad, haptics, sensors and more | Every desktop and mobile OS | Base layer for every device that plugs into a host |
| HID Braille page 0x41 ([Apple reference](https://developer.apple.com/documentation/accessibility/braille-hid-reference-for-connecting-to-apple-platforms)) | 6- or 8-dot cells, Perkins keys Dot 1-8 (0x201-0x208), Space (0x209), router keys, pan, D-pad | VoiceOver on iOS/iPadOS 12+, macOS 10.14+, watchOS 7.2+, over USB and Bluetooth | Direct fit for Chordasaurus: a chord arrives as the dot bitfield and the screen reader does the translation |
| HID Eye and Head Trackers page (0x12) | Gaze point, eye position, tracker status | Windows Eye Control (Windows.Devices.Input.Preview gaze API); standard set up in 2018 by [Tobii, Microsoft, Intel and EyeTech DS](https://windowscentral.com/microsoft-tobii-and-others-collaborate-usb-standard-eye-tracking) | Only if the Talker's eye tracker should drive Windows itself; heavy lift, later |
| [HID over GATT (HOGP 1.0)](https://www.bluetooth.com/specifications/specs/hid-over-gatt-profile-1-0/) | The same HID reports over Bluetooth LE | All current phones and PCs | Talker Watch zero-install keyboard fallback; UNO Q if it goes wireless |
| [HID over I2C 1.0](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/architecture-and-overview) | HID reports on I2C, plus a required GPIO interrupt line; found via ACPI or device tree | Windows 8+ (HIDI2C.sys), Linux i2c-hid | Only for a device that sits inside a PC or SBC; microcontroller hosts don't speak it |
| Switch-interface key convention ([Tapio specs](https://www.orin.com/access/tapio/tapiospecs.html)) | Switch 1 = Space, Switch 2 = Enter, as a USB HID keyboard | Apple Switch Control, [Android Switch Access](https://support.google.com/accessibility/android/answer/6301490?hl=en) (any key can be assigned) | Default mapping for Sip-N-Puff (sip/puff) and any single-switch output |
| 3.5 mm switch jack ([Adafruit guide](https://learn.adafruit.com/diy-adaptive-game-controllers/interfacing-buttons-and-switches)) | Normally-open contact between tip and sleeve; stereo plugs work with ring tied to sleeve | [Xbox Adaptive Controller](https://en.wikipedia.org/wiki/Xbox_Adaptive_Controller) (19 jacks, plus 2 USB-A for sticks), Sony Access controller (4 jacks), Hori Flex (18 jacks), every switch interface | Universal output: an opto-MOSFET or open-drain closure makes any of your devices a "switch" for any of this gear |

The Xbox Adaptive Controller also speaks Bluetooth Classic HID, BLE (since a 2021 firmware update) and USB, but its jacks are the easy way in; its USB-A ports expect a gamepad, which is how the autofire device could plug in.

Page 0x12 comes from the HID Usage Tables; the Microsoft API pages I opened don't print the number, so check it against HUT 1.7 before writing a descriptor.

## **Accessory bus conventions**

Qwiic and STEMMA QT standardize the wire, not the bytes: above the connector, every vendor invents its own register map.

| Convention | Defines | Limits | Fit |
| :---- | :---- | :---- | :---- |
| [STEMMA QT / Qwiic](https://learn.adafruit.com/introducing-adafruit-stemma-qt?view=all) | JST SH 1.0 mm 4-pin: GND (black), V+ (red), SDA (blue), SCL (yellow); I2C only | STEMMA QT devices take 3-5 V and level-shift; Qwiic devices are 3.3 V only, pull-ups on the device | Use for every inter-device port; design to Qwiic (3.3 V) since all your MCUs are 3.3 V |
| [Adafruit Seesaw](https://learn.adafruit.com/adafruit-seesaw-atsamd09-breakout/reading-and-writing-data) | Write [module base, function], then a delay, then read; default 0x49, A0/A1 straps add 1-3; 100 kHz recommended | GPIO/ADC/encoder/keypad semantics, not "breath" or "phrase"; the Adafruit libraries check the hardware ID byte | Right for the MSPM0 I/O-expander role it already fills; wrong shape for device-level events |
| SMBus / plain register map | 1-byte register pointer, then read | Repeated-start reads hit the CircuitPython RP2 I2CTarget flag bug (adafruit/circuitpython #9232) | What Sip-N-Puff avoids by using write, STOP, separate read |
| HID over I2C | Self-describing HID descriptor on I2C | Needs an interrupt GPIO and an OS HID stack on the host | Not for MCU-to-MCU links |

Your Sip-N-Puff target protocol (0x42, bare 8-byte read = report, one-byte page select, then STOP, then a separate read) already sits in the safe part of this space, and it worked on hardware with the Tufty badge on Dec 3.

## **Formal accessibility interop standards**

The formal standards either were withdrawn, classify products, or describe content; none defines a wire protocol you could implement.

| Standard | Status | What it is | Use to you |
| :---- | :---- | :---- | :---- |
| [ISO/IEC 24752-1:2014](https://www.iso.org/standard/60821.html) Universal Remote Console | Withdrawn (the 2008 edition was withdrawn too) | XML "socket" descriptions so any controller could drive any appliance | None; don't cite it as current |
| [ISO 9999:2022](https://www.iso.org/standard/72464.html), edition 7 | Published, marked "to be revised" | Classification and terminology of assistive products | Grant and catalogue wording only (AAC devices sit in the communication and information class) |
| IEEE 11073 personal health device family | Current | Health telemetry (scales, oximeters) | Not a fit for input or AAC devices |
| [Open Board Format](https://blog.mycoughdrop.com/unlocking-board-files) (.obf JSON, .obz zip with assets) | Open-licensed, released by CoughDrop in 2015; listed under [OpenAAC](https://github.com/open-aac/openaac.org/blob/master/_index.md) open exports | AAC boards: buttons, labels, images, sounds, links between boards | Real fit for the Talker's phrase libraries (the 10,000-phrase set), so speech-therapist tools and apps like CoughDrop and Cboard can import them |

The nearest thing to an assistive interop standard in daily use is HID itself, especially the Braille page, which is why the host side of the recommendation is HID-only.

## **How your devices map onto these standards**

Every device already has, or is getting, a standard host path; the gap is the device-to-device bus, where each one has its own bytes.

| Device | Talks today | Host standard to adopt | Accessory bus | Switch jack |
| :---- | :---- | :---- | :---- | :---- |
| Sip-N-Puff (RP2350, CircuitPython) | I2C target 0x42, 8-byte report, pages I/P/T proposed; encoder outputs; XAC capability bit | HID keyboard, sip = Space, puff = Enter (Tapio default) | Reference implementation of the common protocol | Two closures (sip, puff) for XAC and switch interfaces |
| T-Rex Talker (Fruit Jam / MVP, RP2350) | MSPM0 Seesaw at 0x49; USB HID input path; I2C output planned (GPIO18/19, or buffered GPIO20/21) | HID keyboard/consumer for phrase or key output | Controller on its sensor bus; target port speaks the common protocol | Optional output to drive other switch gear |
| Talker Watch | Custom BLE phrase-ID protocol with STARTED ack; BLE HID keyboard fallback | HOGP keyboard (already planned) | None | None |
| Chordasaurus (UNO Q) | FunctionFS HID keyboard daemon on the usb-keyboard branch | Composite HID: keyboard plus Braille page 0x41 (Dot 1-8, Space) so VoiceOver reads chords natively | Optional target port | None |
| Autofire device | Not reviewed here | HID gamepad button, or closure into an XAC jack | None | Closure output |
| HIL tester (MDD) | USB to PC or Ventuno Q; ID EEPROM on every PCB | n/a | Controller: reads each DUT's ID page to know what is plugged in | Can generate closures to test switch inputs |

Two small wins fall out of this: the MDD's per-board ID EEPROM can use the same ID page layout, and the Talker's phrase IDs on the Watch link can be OBF button ids, so one phrase set drives both.

## **Common protocol: sketch and tradeoffs**

Generalize the Sip-N-Puff target protocol into one shared convention: every device reduces to "N logical switches plus a few analog values", which maps straight onto HID keys and switch jacks.

### **Options compared**

| Option | Pros | Cons | Verdict |
| :---- | :---- | :---- | :---- |
| A. Common convention from the Sip-N-Puff protocol | Already works on hardware; CircuitPython-target friendly (write, STOP, read); tiny; readable | Only your hosts speak it, so it needs a published spec and a host driver | **Recommended** |
| B. Seesaw for every device | Existing Arduino and CircuitPython drivers | Hardware-ID check in the libraries; GPIO/keypad semantics; 2-byte framing plus delay | Keep for the MSPM0 only |
| C. HID over I2C | OS-native on Windows and Linux; self-describing | Interrupt GPIO, descriptor plumbing; MCU hosts can't read it | Only if a device ever sits inside a PC or SBC |
| D. No common layer | No work now | A new driver per device pair; the MDD can't auto-identify DUTs | Not recommended |

### **Register sketch (option A)**

All transactions: optional one-byte write (page select or command), STOP, then a separate 8-byte read. A bare read returns the device's primary report; after a page read the pointer falls back to it.

| Write | Page | Bytes 0-7 | Scope |
| :---- | :---- | :---- | :---- |
| (none) | Primary report | Device-specific; Sip-N-Puff keeps its v1 layout unchanged | Per device |
| I 0x49 | ID | 0-2 device tag ('SNP', 'TLK', 'CHD', 'AFR') · 3 protocol version · 4-5 firmware major/minor · 6 capability bits · 7 own address | Common |
| E 0x45 | Events | 0 sequence counter · 1 events queued · 2-3 logical switch bitmap (16 switches, 1 = active) · 4 last event code · 5 event argument · 6-7 timestamp ms (low 16 bits) | Common |
| A 0x41 | Analog | 0-7 up to four int16 values, little-endian (pressure, axes, level) | Common |
| R Z C | Commands | Recenter, rezero, clear latches (existing) | Common |
| Other upper-case letters | Reserved for future common pages |  | Common |
| Lower-case letters | Device pages (Sip-N-Puff P and T move here or stay as legacy aliases) |  | Per device |

Addresses stay assigned per device: 0x42/0x43 Sip-N-Puff, 0x47 mini BMP585 sensor, 0x49 Talker MSPM0 Seesaw. Bus rules: Qwiic 3.3 V, 100 kHz default, hosts tolerate clock stretching up to one loop tick.

### **Deliverables if you go ahead**

* ☐ Write the convention as one markdown spec in a repo (ID, Events, Analog pages, address table)
* ☐ Add the E and A pages to the Sip-N-Puff i2c-target-badge firmware
* ☐ Ship a CircuitPython host driver that reads any device as switches plus analog
* ☐ Map logical switches to HID keys (Space/Enter default) and to closure outputs in one shared table
* ☐ Add the Braille page to the Chordasaurus HID descriptor
* ☐ Export one Talker phrase shelf as .obz and test-import it in an OBF app

## **Sources**

Pages opened on Dec 6, 2026, plus your Dec 4 Sip-N-Puff I2C target proposal and Talker I2C output notes.

* [USB-IF HID page](https://usb.org/hid): HUT 1.7 current; HUTRR 118 Haptics Expansion and 119 Contextual Assistance approved
* [Apple: Braille HID reference for connecting to Apple platforms](https://developer.apple.com/documentation/accessibility/braille-hid-reference-for-connecting-to-apple-platforms)
* [Windows Central: USB HID standard for eye tracking (May 2018\)](https://windowscentral.com/microsoft-tobii-and-others-collaborate-usb-standard-eye-tracking)
* [Bluetooth SIG: HID over GATT Profile 1.0](https://www.bluetooth.com/specifications/specs/hid-over-gatt-profile-1-0/)
* [Microsoft: HID over I2C architecture](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/architecture-and-overview)
* [Origin Instruments: Tapio specifications](https://www.orin.com/access/tapio/tapiospecs.html)
* [Google: Set up Switch Access for Android](https://support.google.com/accessibility/android/answer/6301490?hl=en)
* [Adafruit: DIY adaptive game controllers, buttons and switches](https://learn.adafruit.com/diy-adaptive-game-controllers/interfacing-buttons-and-switches)
* [Wikipedia: Xbox Adaptive Controller](https://en.wikipedia.org/wiki/Xbox_Adaptive_Controller)
* [Adafruit: Introducing STEMMA QT](https://learn.adafruit.com/introducing-adafruit-stemma-qt?view=all)
* [Adafruit: Seesaw reading and writing data](https://learn.adafruit.com/adafruit-seesaw-atsamd09-breakout/reading-and-writing-data)
* [ISO/IEC 24752-1:2014](https://www.iso.org/standard/60821.html)
* [ISO 9999:2022](https://www.iso.org/standard/72464.html)
* [CoughDrop: Unlocking AAC board files](https://blog.mycoughdrop.com/unlocking-board-files)
* [OpenAAC index](https://github.com/open-aac/openaac.org/blob/master/_index.md)