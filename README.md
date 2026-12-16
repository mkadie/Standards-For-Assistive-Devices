> **Unreviewed ADHD slop / Brain Dump post AI assistant pass**

# Open Input Electronic Signaling Standards

*Repository: Standards For Assistive Devices. Name chosen by the owner 2026-12-04.*

Open, small communication standards so that **assistive input devices** work with the
things people want to control, with the **least integration work** on both sides.
Examples of input devices: sip-and-puff, switches, head pointers, joysticks, chord
keyboards. Examples of things to control: computers, phones, game controllers, badges,
toys, communication (AAC) devices.

**Status: draft, private.** Nothing here is final. It goes public after a quick review,
together with the push / merge of every repository that adopts it. Open decisions are
tracked as issues.

## The two core documents

| document | question it answers | contents |
|---|---|---|
| **[standards/INTERFACES.md](standards/INTERFACES.md)** | **How** do devices connect? | USB HID, Bluetooth HID, 3.5 mm switch jacks and the Xbox Adaptive Controller (XAC), I2C (OIR), Seesaw and Pimoroni Qw/ST Pad compatibility, serial; the rules every interface follows; the restricted interfaces |
| **[standards/MAPPING.md](standards/MAPPING.md)** | **What** does each input mean, on every interface? | the eight standard actions, pointer and typed keys, defined by **USB HID usages** (the baseline). Crosswalks to keyboards and operating systems (Linux, Windows, Android), gamepads by position (Linux, W3C, SDL3, XInput), the XAC jacks, and console labels |

Every interface carries the same mapping. A device turns the user's body into
**actions**: UP, DOWN, LEFT, RIGHT, SELECT, BACK, HOME, AUX. A host turns actions into its
own controls. Neither needs to know about the other.

**Wire formats** for the interfaces we define ourselves:

* [standards/OIR-I2C.md](standards/OIR-I2C.md): the **Open Input Report** over I2C
  (Qwiic). One plain 8-byte read; the action bits; an optional pointer and HID key
  events.
* [standards/HID-BASIS.md](standards/HID-BASIS.md): **HID as the basis of every interface**
  (draft 0.2, Dec 15): the HID report descriptor is a device's main description, and every
  interface carries the same descriptor and reports. It supersedes the Dec 11 review.
* [standards/DESCRIPTOR.md](standards/DESCRIPTOR.md): how any device **describes itself**
  (short name, capability profiles, gesture labels), the same on every interface, and
  how a host matches a device it has never seen, so new devices just work (proposed).
* [standards/I2C-ADDRESSES.md](standards/I2C-ADDRESSES.md): which I2C addresses assistive
  devices use (the block 0x64–0x67, default 0x64), how they are made adjustable and set by command,
  and room for automatic assignment later.

## Why

An assistive device is only as useful as the number of things it can drive. Where an
open, universal interface exists, the device should work **unmodified**:

* USB HID on a computer;
* the XAC's switch jacks.

Many affordable devices only have an *open port* with no *input path*. For example, a
badge has a Qwiic I2C socket, but none of its apps read it. These standards define the
missing pieces and tie every interface to one mapping. The worked example is in
[Badgeware_Tufty: docs/standard-test-devices.md](https://github.com/mkadie/Badgeware_Tufty/blob/main/docs/standard-test-devices.md).

## Background

* [docs/related-standards.md](docs/related-standards.md): the existing standards and what
  we take from each.
* [docs/communication-standards-review.md](docs/communication-standards-review.md): the review
  behind these standards, with its notes and decisions in a History section.
* [docs/ip-notes.md](docs/ip-notes.md): patents, copyright and trademarks. Why USB HID is
  open enough to be the baseline, why restricted systems' mappings are still listed, and
  questions for a lawyer.

## Licence, patents, contributing

* **Text: CC BY-SA 4.0** (share-alike). Adapt and expand it, and keep adaptations open.
  See [LICENSE.md](LICENSE.md).
* **Patents: a royalty-free pledge** from every contributor, with a note on external and
  international law we cannot foresee. See [PATENTS.md](PATENTS.md).
* **Code: MPL-2.0** (share-alike per file, embeddable in any firmware). See
  [LICENSE.md](LICENSE.md).
* **Contributing** (an issue, a pull request, a comment taken into the text) means
  accepting both LICENSE.md and PATENTS.md for your contribution.

## Work plan (issues)

1. Survey the existing standards and decide what to integrate.
2. Gather what our repositories already propose and use (SipNPuff, Badgeware_Tufty,
   chord_braille, LowCostAirIsolator, Uno-Q-Eye-Tracking, T-Rex_talker_interactive,
   NeedsBoard, MSPM0_Seesaw, Esp32_p4_TTS, MakeGoodPowerChair, bunnyfeedingfrenzy).
3. Review it all and fold it into the standards (draft 0.2).
4. Update every repository to comply, each with a short compliance document. Go public at
   the same time.
5. Owner decisions.
6. Reference drivers, device libraries and a conformance tester.
7. Gamepad mappings and the IP check before going public.
8. Research items (low priority): BACK / AUX on hosts without those buttons, and who owns
   long-puff HOME.
