# Existing standards and what to take from them

A first survey, made 2026-12-04, for issue "Survey related standards".

Each entry says what the standard is and how it relates to OIR (`standards/OIR-I2C.md`).
The verdict is a **proposal**. Facts marked *(verify)* come from memory or secondary
sources and must be checked against the primary document before the standard relies on
them.

| # | standard | what it is | relation to OIR | proposed verdict |
|---|---|---|---|---|
| 1 | **USB HID + HID Usage Tables** (usb.org) | the universal keyboard, mouse and gamepad protocol; every OS has drivers | OIR reuses the keyboard usage IDs (page 0x07) for its action → key mapping and for typed keys | **Adopt** the codes. Devices with USB should offer HID. |
| 2 | **HID over I2C** (Microsoft, v1.0; ACPI ID `PNP0C50`) | real HID on I2C, used for laptop touchpads and keyboards; inbox drivers in Windows 8+ and Linux (`i2c-hid`) | does the same job as OIR, but needs descriptors, a register protocol and an interrupt line, which is too much for small MicroPython hosts | **Bridge, don't replace.** Keep OIR's semantics HID-compatible. Consider an optional "HID-over-I2C mode" for hosts with an OS (Linux boards such as the UNO Q). |
| 3 | **3.5 mm switch jack** (de facto AT standard) | mono plug, normally-open switch between tip and sleeve; stereo jacks carry two switches; standard headphone splitters do not work for this | the simplest "device": one action per switch | **Adopt.** Write a switch profile: which action each jack carries, and how to give an OIR device switch outputs (opto-isolated, as the SipNPuff XAC output already does). |
| 4 | **Xbox Adaptive Controller** | 19 × 3.5 mm jacks, each one controller input; a switch closes a circuit to ground against a pin read at about 1.8 V; remapping in the Xbox Accessories app | a host with switch inputs | **Adopt** as a target. Add an "action → XAC jack" table to the mapping. Never drive 3.3 V into the jacks; use opto or open-drain outputs. |
| 5 | **W3C Gamepad API, "standard" mapping** | browser gamepad layout: 4 axes, up to 17 buttons in a fixed order *(verify the indices: d-pad 12–15, home 16)* | OIR's gamepad column | **Adopt** for the gamepad column, once the indices are verified against the current spec. |
| 6 | **Adafruit Seesaw** (I2C peripheral framework) | open register protocol (module + function bytes); the Mini I2C Gamepad QT (address 0x50: 2-axis stick + 6 buttons) uses it, with drivers for Arduino, CircuitPython and Linux (`adafruit-seesaw` gamepad driver). We already have **MSPM0_Seesaw** | an existing, widely supported I2C input device protocol | **Strong candidate.** Add a "Seesaw gamepad compatibility" option, so an OIR device can also appear as a Gamepad QT and existing drivers work unmodified. Weigh it against OIR's one-plain-read simplicity (Seesaw needs a register write before each read). |
| 7 | **ISO/IEC 13066** (IT–AT interoperability) | requirements for interoperability between IT and assistive technology, centred on accessibility APIs | software / OS level, not a wire format | **Cite** in the rationale. Not a wire-level input. |
| 8 | **Platform switch access** (Android Switch Access, Apple Switch Control) *(verify)* | the OS lets the user drive the whole UI with one or more switches, which arrive as keyboard keys or switch-interface buttons | an OIR → USB / Bluetooth HID bridge makes any OIR device a switch for these | **Use** through the HID mapping. Document which keys each platform takes by default. |
| 9 | **Existing I2C keypads / joysticks** (M5Stack CardKB, SparkFun Qwiic Keypad and Qwiic Joystick, BBQ10 keyboard) *(verify details)* | each has its own address and report format | they show the problem: every one needs its own driver | **Learn from** them. Possibly have hosts read one or two of them as OIR equivalents. |
| 10 | **Makers Making Change open designs** (Neil Squire Society): LipSync, **OpenAT Joysticks** (Oak, Birch, Redwood, Forest Hub, Ivy Nunchuck adapter) | community-built AT; USB HID and 3.5 mm outputs; built by volunteers, the requester pays for materials (OpenAT materials about $75; Forest Hub about $55–100) | devices the eco-system must interoperate with | **Align**: make our devices drop-in compatible at their jacks and USB, and propose OIR to them. |
| 11 | **"XDA"** | not found in this survey | — | **Ask the owner** what was meant (perhaps the XAC, entry 4). |

## Sources

* HID over I2C: [Microsoft, HID Over I2C Protocol Specification](https://learn.microsoft.com/en-us/previous-versions/windows/hardware/design/dn642101(v=vs.85)); [Architecture and overview](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/architecture-and-overview).
* Seesaw gamepad: [Adafruit Gamepad QT guide](https://learn.adafruit.com/gamepad-qt?view=all); [Linux device-tree binding](https://www.kernel.org/doc/Documentation/devicetree/bindings/input/adafruit%2Cseesaw-gamepad.yaml).
* Switch jacks: [Adafruit, DIY adaptive game controllers](https://learn.adafruit.com/diy-adaptive-game-controllers?view=all); [Origin Instruments Swifty](https://www.orin.com/access/swifty); [Lancaster University paper](https://eprints.lancs.ac.uk/id/eprint/224120).
* XAC: [Xbox Adaptive Controller](https://www.xbox.com/en-US/accessories/controllers/xbox-adaptive-controller); [Wikipedia](https://www.wikipedia.org/wiki/Xbox_Adaptive_Controller).
* W3C Gamepad: [W3C Gamepad (working draft)](https://www.w3.org/TR/2021/WD-gamepad-20210408/).
* ISO/IEC 13066-1: [catalogue entry](https://standards.iteh.ai/catalog/standards/iso/4ee5b352-8e61-4dee-b1e5-b9ce58dab73e/iso-iec-13066-1-2011).
* Makers Making Change: [OpenAT Joysticks announcement (Neil Squire)](https://www.neilsquire.ca/openat-joysticks-to-increase-digital-access-for-canadians-with-disabilities/); [Oak Compact Joystick](https://www.github.com/makersmakingchange/Oak-Compact-Joystick); [Forest Joystick Mouse Hub](https://www.github.com/makersmakingchange/Forest-Joystick-Mouse-Hub); [LipSync Wireless](https://github.com/makersmakingchange/LipSync-Wireless).
