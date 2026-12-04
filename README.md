# Standards For Assistive Devices

Open, small communication standards so that **assistive input devices** work with the
things people want to control, with the **least integration work** on both sides.
Examples of input devices: sip-and-puff, switches, head pointers, joysticks, chord
keyboards. Examples of things to control: computers, phones, game controllers, badges,
toys, communication (AAC) devices.

**Status: draft, private.** Nothing here is final. It goes public after a quick review,
together with the push / merge of every repository that adopts it. The open decisions
are listed in each standard and tracked as issues.

## Why

An assistive device is only as useful as the number of things it can drive. Where an
open, universal interface exists, the device should work **unmodified**:

* USB HID on a computer;
* the 3.5 mm switch jacks on the Xbox Adaptive Controller.

Many affordable devices only have an *open port* with no *input path*. For example, a
badge has a Qwiic I2C socket, but none of its apps read it. These standards define that
missing input path, so a host that implements it once works with every conforming
device. The worked example and the full argument are in
[Badgeware_Tufty: docs/standard-test-devices.md](https://github.com/mkadie/Badgeware_Tufty/blob/main/docs/standard-test-devices.md).

## The interfaces of the eco-system

| interface | standard | here | status |
|---|---|---|---|
| USB | USB HID (keyboard, mouse, gamepad) and the HID Usage Tables | adopted as-is; the action → key mapping is in OIR §5 | existing |
| Switch | 3.5 mm switch jack (tip = switch, sleeve = ground, normally open) | adopted as-is; profile to write | existing, de facto |
| Game | Xbox Adaptive Controller (XAC) 3.5 mm jacks; gamepads by position (Linux / SDL / W3C / Android) | [docs/gamepads-and-ip.md](docs/gamepads-and-ip.md) §2 | existing; mapping drafted |
| **I2C** | **Open Input Report (OIR)**: one 8-byte read, 8 standard actions, optional pointer and keys | [standards/OIR-I2C.md](standards/OIR-I2C.md) | **draft 0.1** |

The common core is the **eight standard actions**: UP, DOWN, LEFT, RIGHT, SELECT, BACK,
HOME, AUX. Each has one fixed mapping to a keyboard key, a gamepad button, a mouse
button and a switch input. A device maps the user's body (sip, puff, head, joystick) to
actions. A host maps actions to its own controls. Neither needs to know about the other.

## Contents

* [standards/OIR-I2C.md](standards/OIR-I2C.md): the I2C standard (draft 0.1).
* [docs/related-standards.md](docs/related-standards.md): existing standards, and what
  to adopt from each.
* [docs/gamepads-and-ip.md](docs/gamepads-and-ip.md): the gamepad mapping (positional
  names), and what patents, copyright and trademarks allow.

## Work plan (issues)

1. Survey the existing standards and decide what to integrate.
2. Gather what our repositories already propose and use (SipNPuff, Badgeware_Tufty,
   chord_braille, LowCostAirIsolator, Uno-Q-Eye-Tracking, T-Rex_talker_interactive,
   NeedsBoard, MSPM0_Seesaw, Esp32_p4_TTS, MakeGoodPowerChair, bunnyfeedingfrenzy).
3. Review it all and fold it into the standards (draft 0.2).
4. Update every repository to comply, each with a short compliance document.
5. Reference drivers, device libraries and a conformance tester.

## Licence

**CC BY-SA 4.0** (share-alike): adapt and expand it, and keep adaptations
open. See [LICENSE.md](LICENSE.md). Still open: a contributor patent pledge, and the
licence for code.
