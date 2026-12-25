> **Reviewed by the author on 2026-12-20**, in a walk-through of its decisions
> ([Revision history](#revision-history)). A review may or may not have been sufficient.

# Assistive Device Communication Standards for Interoperability

*Repository: Standards For Assistive Devices (name chosen by the author, 2026-12-04).
Earlier working title: Open Input Electronic Signaling Standards.*

Open, small communication standards so that **assistive input devices** work with the
things people want to control, with the **least integration work** on both sides.
Examples of input devices: sip-and-puff, switches, head pointers, joysticks, chord
keyboards. Examples of things to control: computers, phones, game controllers, badges,
toys, communication (AAC) devices.

**Goal.** To give the user as much power as possible, with as little frustration and
as little outside help as possible. A device should be as easy to configure and customize
as it can be, and we strive to make it so that no configuration is required for
interoperability. We aim for a device to be set up at the earliest of these layers that
can do it, in this order (our victory layers):

1. **The device itself.** It is encompassing enough, or fits a niche so perfectly, that
   it does not really need configuration. Example: a button labelled "Emergency" that
   says "I have an emergency".
2. **The user**, who can reconfigure the device within their own abilities.
3. **The user's caregiver, teacher or parent.**
4. **A mildly tech-savvy friend:** someone who can program a little in Python, or who
   understands enough XML to configure something.
5. **A professional.**

**Status: draft, open for review.** Nothing here is final. It is a
proposal, and input is welcome from everyone, especially USB, HID and protocol experts:
open an issue here, use the [contact form](https://tssfaa.com/contact.html) or write to
main@tssfaa.com. The paper that explains the proposal is
[docs/communication-standards-paper.md](docs/communication-standards-paper.md); the full
record behind it is [docs/communication-standards-review.md](docs/communication-standards-review.md).
The files under `standards/` are the normative text.

**A note on the history.** After many continuous hours of work, the author put some
things into this repository that did not belong here or were inapposite. Those were moved
or removed before public release.

## The documents

**The basis:**

* [standards/HID-BASIS.md](standards/HID-BASIS.md): **HID as the basis of every interface**
  (draft 0.2, Dec 15): the HID report descriptor is a device's main description, and every
  interface carries the same descriptor and reports. It supersedes the Dec 11 review.

**Built on it:**

| document | question it answers | contents |
|---|---|---|
| **[standards/INTERFACES.md](standards/INTERFACES.md)** | **How** do devices connect? | USB HID, Bluetooth HID, 3.5 mm switch jacks and the Xbox Adaptive Controller (XAC), I2C (OIR), Seesaw and Pimoroni Qw/ST Pad compatibility, serial; the rules every interface follows; the restricted interfaces |
| **[standards/MAPPING.md](standards/MAPPING.md)** | **What** does each input mean, on every interface? | the eight standard actions, pointer and typed keys, defined by **USB HID usages** (the baseline). Crosswalks to keyboards and operating systems (Linux, Windows, Android), gamepads by position (Linux, W3C, SDL3, XInput), the XAC jacks, and console labels |

Every interface carries the same mapping. A device turns the user's body into
**actions**: UP, DOWN, LEFT, RIGHT, SELECT, BACK, HOME, AUX. A host turns actions into its
own controls. Neither needs to know about the other.

**Wire formats and the device description**, for the interfaces we define ourselves:

* [standards/OIR-I2C.md](standards/OIR-I2C.md): the **Open Input Report** over I2C
  (Qwiic). One plain 8-byte read; the action bits; an optional pointer and HID key
  events.
* [standards/DESCRIPTOR.md](standards/DESCRIPTOR.md): how any device **describes itself**
  (short name, capability profiles, gesture labels), the same on every interface, and
  how a host matches a device it has never seen, so new devices just work (proposed).
* [standards/I2C-ADDRESSES.md](standards/I2C-ADDRESSES.md): which I2C addresses assistive
  devices use (the block 0x64–0x67, default 0x64), how they are made adjustable and set by command,
  and room for automatic assignment later.

**For every device:**

* **[standards/CONFIGURATION.md](standards/CONFIGURATION.md)**: **settings in a text file, and
  the optional lock on it** (first draft, proposed), described for the Sip-N-Puff.
* **[standards/SECURITY.md](standards/SECURITY.md)**: **security and recovery** (first draft,
  proposed). How to keep bad actors out without locking the user out. Optional and
  recommended: a sip-and-puff ships open, a household robot ships guarded, and anything with
  a lock has a published way back in for a good repairer.

**Code that implements them:**

* [USB_All_Transports](https://github.com/mkadie/USB_All_Transports): a library for Python, MicroPython and CircuitPython that
  carries HID descriptors and reports over other connections, as host and as device. It
  starts with HID over I2C (INTERFACES.md §7b); this is the alpha version
  of that first transport layer, untested on real hardware. Hardware testing will happen in
  early January 2027.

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
* [docs/communication-standards-paper.md](docs/communication-standards-paper.md): the paper
  that explains the proposal (the lean copy).
* [docs/communication-standards-review.md](docs/communication-standards-review.md): the full
  record of the same paper, with the Dec 11 review, the history, the source check and the
  revision history. Both are generated from one working document with
  [tools/doc2md.py](tools/doc2md.py); change the standards files by pull request, and
  the paper by issue or comment.
* [docs/ip-notes.md](docs/ip-notes.md): licences, copyright and trademarks. Why USB HID is
  open enough to be the baseline, the other existing standards we use, and why restricted
  systems' mappings are still listed.

* **Studies with people** are proposed, listed and reported in
  [Assistive_Device_Studies](https://github.com/mkadie/Assistive_Device_Studies).

## Licence, patents, contributing

* **Text: CC BY-SA 4.0** (share-alike). Adapt and expand it, and keep adaptations open.
  See [LICENSE.md](LICENSE.md).
* **Patents: no pledge in this draft.** The author intends to add one when this work is
  set up as a business. See [PATENTS.md](PATENTS.md).
* **Code: MPL-2.0** (share-alike per file, embeddable in any firmware). See
  [LICENSE.md](LICENSE.md).
* **Contributing** (an issue, a pull request, a comment taken into the text) means
  accepting LICENSE.md for your contribution.

## Names and acknowledgments

Other makers' names are used here only to say what a device works with or where an idea
came from. They belong to their owners, and no endorsement is implied.

| name | whose it is | used here for |
|---|---|---|
| [Qwiic](https://www.sparkfun.com/qwiic) | SparkFun | the 4-pin JST-SH I2C connector system |
| [STEMMA QT](https://learn.adafruit.com/introducing-adafruit-stemma-qt) | Adafruit | the same connector and pin order |
| [Qw/ST](https://learn.pimoroni.com/article/what-is-qwst) | Pimoroni | the same connector and pin order |
| ESLOV | Arduino | the pin order of the 5-pin connector with the interrupt (ours carries 3.3 V on pin 1, where ESLOV has 5 V) |
| [Seesaw](https://learn.adafruit.com/adafruit-seesaw-atsamd09-breakout) | Adafruit | an I2C helper protocol we stay compatible with |
| [Xbox, Xbox Adaptive Controller](https://www.xbox.com/en-us/accessories/controllers/xbox-adaptive-controller) | Microsoft | a host with 3.5 mm switch jacks; console labels in compatibility tables |
| PlayStation | Sony Interactive Entertainment | console labels in compatibility tables |
| HID over I2C | Microsoft | the protocol proposed for HID data on I2C |
| USB, HID | USB Implementers Forum | the basis of the standards |
| Bluetooth | Bluetooth SIG | HID over GATT |
| I2C | developed by Philips Semiconductors, now NXP | a bus our devices use through ICs that implement it |

The standards are written by Michael "T-Rex" Kadie and drafted with an AI system (Claude,
Anthropic) under his direction ([LICENSE.md](LICENSE.md)).

## Work plan (issues)

1. Survey the existing standards and decide what to integrate.
2. Gather what our repositories already propose and use (the list is in
   [docs/device-inventory.md](docs/device-inventory.md)).
3. Review it all and fold it into the standards (draft 0.2).
4. Update every repository to comply, each with a short compliance document.
5. Author decisions.
6. Reference drivers, device libraries and a conformance tester.
7. Gamepad mappings.
8. Research items (low priority): BACK / AUX on hosts without those buttons, and who owns
   long-puff HOME.

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-25 | Security and recovery: SECURITY.md and CONFIGURATION.md, with changes in HID-BASIS (rule 13, point 32), DESCRIPTOR (record 0x10), INTERFACES and I2C-ADDRESSES. *Not yet reviewed by the author* | The author asked for optional, recommended security through the whole chain, with a way back in |
| 2026-12-25 | Link to the USB_All_Transports library, here and in INTERFACES.md §7b. *Not yet reviewed by the author* | The author asked for links both ways |
| 2026-12-20 | The name of the standards is now "Assistive Device Communication Standards for Interoperability" (was "Assistive Device Communication Standards") | The author, Dec 20 |
| 2026-12-20 | Reviewed by the author in a walk-through. The lead name is "Assistive Device Communication Standards" (was "Open Input Electronic Signaling Standards"); HID-BASIS leads the list of documents; "the owner" is now "the author" | The author's rulings in the review |
| 2026-12-20 | Goal and victory layers added; the goal says we strive to make it so that no configuration is required for interoperability | The author's direction |
| 2026-12-20 | Public release: status, a note on the history, names and acknowledgments, no patent pledge in this draft | Public release |
| 2026-12-20 | Names: the ESLOV entry says our 5-pin connector uses its pin order, with 3.3 V on pin 1 where ESLOV has 5 V | The author's ruling of Dec 20: a purely 3.3 V system |

A review may or may not have been sufficient. Parts that may require further review are
marked where they stand.
