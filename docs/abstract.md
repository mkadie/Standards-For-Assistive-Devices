# Abstract: Assistive device communication standards for interoperability

Dec 22, 2026 · Michael “T-Rex” Kadie, TSSFAA (T-Rex Successful, Slightly Famous, Autistic Adult)

*May require further review.*

Assistive input devices are only as useful and lasting as their connection to the things they control. When a device speaks only its maker’s protocol, a change in the user’s needs, or at the maker, can end its use. Implant and exoskeleton users have been left without working devices when makers failed or withdrew support, while the 3.5 mm switch jack and the USB HID braille page show what shared interfaces make possible. We propose the Assistive Device Communication Standards for Interoperability, an open standard built on USB HID, so that an assistive input device works the first time it is plugged in, on any host, with nothing to install. Three principles follow from this: interoperability should require no configuration, any configuration is done in human-readable text, and the user’s configuration wins when there is a conflict. Each device presents as a standard HID device that hosts already know, such as a keyboard, mouse or gamepad, and uses the existing braille and eye-tracker pages where they fit. Its internals stay a black box, and it adds records only for what HID cannot express: a unique ID, labels, layout, and settings that travel with the user. The same report descriptor and reports are carried unchanged over Bluetooth LE, I2C, SPI, UART, CAN and network links, with a 3.3 V I2C connector, interrupt line and discovery scheme proposed; contact closures remain supported as the base tier. Configuration IDs stay within the ISO/IEEE 11073-20601 extended range, and configuration changes borrow its pattern, without claiming conformance. The core has been demonstrated with a Sip-N-Puff driving an AAC device over USB HID, then plugged into a Fruit Jam, a Raspberry Pi and a Windows PC to play a game. The draft standard and the paper are open for review at [github.com/mkadie/Standards-For-Assistive-Devices](https://github.com/mkadie/Standards-For-Assistive-Devices).

The full paper: [communication-standards-paper.md](communication-standards-paper.md) ([PDF](communication-standards-paper.pdf)).

## Revision history

| Date | What changed | Why |
|---|---|---|
| Dec 22, 2026 | First version, the same text as the abstract in the paper | Author asked for the abstract as its own document |
