# Assistive device communication standards for interoperability: review and recommendation

*Generated from the author’s working document; this is the full record. The lean paper is [communication-standards-paper.md](communication-standards-paper.md). To propose a change, open an issue or use the contact given under Discussion.*

Dec 20, 2026 · Michael “T-Rex” Kadie, TSSFAA (T-Rex Successful, Slightly Famous, Autistic Adult) · draft 5, Dec 20, 2026 (draft 4: Dec 19; draft 3: Dec 17; draft 2: Dec 11; draft 1: Dec 6)

**Reviewed** by the author on Dec 20, 2026 (Revision history). A review may or may not have been sufficient.

**Status, Dec 19, 2026: a proposal, open for review.** This paper explains the proposal and the reasons behind it. The normative text is in the files under `standards/` of the [Standards-For-Assistive-Devices repository](https://github.com/mkadie/Standards-For-Assistive-Devices) (draft 0.2), with [standards/HID-BASIS.md](https://github.com/mkadie/Standards-For-Assistive-Devices/blob/main/standards/HID-BASIS.md) as the basis. Where this paper and those files differ, the files win, and the difference is an error to report. Appendix F is the review of Dec 11 with later corrections; where it differs from the main text or from the standards files, they win. The History and the Revision history record what changed and why. The repository carries this paper in two forms, generated from the same text: the full record (docs/communication-standards-review.md) and a lean copy without Appendices F to H and the revision log (docs/communication-standards-paper.md).

## Our goal

Our goal is to give the user as much power as possible, with as little frustration and as little outside help as possible. So a device should be as easy to configure and customize as it can be, and we strive to make it so that no configuration is required for interoperability. We aim for a device to be set up at the earliest of these layers that can do it, in this order (our victory layers, Figure 1):

1. **The device itself.** It is encompassing enough, or fits a niche so perfectly, that it does not really need configuration. Example: a button labelled “Emergency” that says “I have an emergency”.
2. **The user**, who can reconfigure the device within their own abilities.
3. **The user’s caregiver, teacher or parent.**
4. **A mildly tech-savvy friend:** someone who can program a little in Python, or who understands enough XML to configure something.
5. **A professional.**

![Five stacked steps numbered 1 to 5, each with a pile of gold coins. The piles shrink from 15 coins at step 1, the device itself, to one coin at step 5, a professional.](figures/fig-victory-layers.png)

Figure 1. The victory layers. The earlier a device can be set up, the bigger the win; each later layer needs more outside help.

A device that produces full keyboard output, such as a chord keyboard or a Sip-N-Puff used as the interface to a computer, presents as a standard keyboard. A device with a few fixed keys, such as an extra-large button pad that sends only up, down, left, right, space and enter, lists exactly those keys (Figure 2; Design criteria, Discussion).

![Two rows. A full keyboard declares the standard keyboard definition, and the host’s keyboard picture has every key filled. A button pad with four arrows, Space and Enter declares only those six, and the host’s keyboard picture has only those six keys filled.](figures/fig-key-lists.png)

Figure 2. Key lists (proposed). A device that produces full keyboard output presents the standard keyboard definition. A device with a few fixed keys lists exactly those keys, so a host knows them from the descriptor alone.

## Introduction and background

This document started as a paper of four or five pages for the RESNA conference. It was to discuss the need for a standard, interoperability included, and to give some concrete examples. Mostly it was to be stone soup: we need something, and this is the shape we think it needs. It has grown well beyond that, and that is wonderful. We now have a fairly full-fledged proposal for a standard, ready for review and input.

It is a proposal and not yet a standard, and we do not think it is ready to be submitted as one. We plan to submit it to the [Developers’ Showcase at RESNA 2027](https://www.resna.org/Events/RESNA-2027-Conference/2027-Developers-Showcase). We acknowledge the need for formal standards and what they cost. A paper that discusses a proposed standard can stay outside any paywall, and it can give people with a limited budget enough information to use the proposal.

The core has been demonstrated through 2026. Our Sip-N-Puff plugs into our AAC implementation on an Adafruit Feather, and both are USB HID devices. Core development started on a Raspberry Pi 400 with a keyboard and moved to an Adafruit Fruit Jam with a keyboard[^1]. The device now works the same whether a keyboard or a Sip-N-Puff drives it, and the intent behind that is a core of this standard. That demonstration is not a full implementation of the standard as it is written here. We will extend it to our devices before the next Open Sauce, so that it works transparently over more than one interface. A device with a USB connection is sufficient under this standard; other interfaces, such as I2C, are there to widen adoption at lower cost. The parts our devices do not yet follow did not exist a week ago, so we see this as evolution, not as a compliance problem.

## Why this matters

**An assistive device is only as durable as its connection to the things it controls.** More than 2.5 billion people need one or more assistive products, nearly one billion of them are denied access, and the need is projected to reach about 3.5 billion by 2050 ([WHO and UNICEF 2022](https://www.who.int/news/item/16-05-2022-almost-one-billion-children-and-adults-with-disabilities-and-older-persons-in-need-of-assistive-technology-denied-access--according-to-new-report)). Getting a device does not settle the matter. In a survey of 227 adults with physical disabilities, 507 of the 1,732 devices they had used (29.3%) were abandoned, and a change in the user’s needs or priorities was the strongest of four significant predictors ([Phillips and Zhao 1993](https://doi.org/10.1080/10400435.1993.10132205)). The most reported devices were wheelchairs, canes, bath chairs and walkers, and communication aids were too few to report on, so this is not a rate for input devices. When a device speaks only its maker’s protocol, every change in what the user needs, and every change at the maker, can end its use.

**The people given sight by electronics are the hardest example.** More than 350 blind people received Second Sight’s Argus II retinal implant, which sold for around US $150,000 in the United States. In July 2019 the company told users it was phasing the product out, and in March 2020 it laid off most of its remaining staff. Users were left with no upgrades, a limited stock of replacement video processors and glasses, and implants that cannot be repaired or replaced. One user’s implant shut down in 2013 and never worked again. Another, whose video processor broke in November 2020, had a working system again in February 2021 only because another patient and a doctor supplied spare parts ([Strickland and Harris 2022](https://spectrum.ieee.org/bionic-eye-obsolete)). It was not the first time. By 2002 a recipient of William Dobelle’s cortical implant could drive a car; his later memoir describes seizures during testing, wound breakdown around the connector through the skin and, in the end, complete failure of the device. Dobelle died in October 2004, and the intellectual property passed to a university ([Lewis and Rosenfeld 2016](https://doi.org/10.1016/j.brainres.2015.08.038); [Deseret News 2004](https://www.deseret.com/2004/10/16/19856099/william-dobelle-62-dies/)).

**It is not only vision, and not only implants.** When ATI collapsed in 2019, more than 700 people with its cluster-headache stimulator lost access to the proprietary software needed to recalibrate it. Nuvectra filed for bankruptcy the same year with its spinal-cord stimulator in at least 3,000 people. The Freehand implant restored hand and arm movement for about 250 to 350 people[^2]; its maker closed in 2001, and the university that developed it has kept units running from old component stock and grant money ([Drew 2022](https://doi.org/10.1038/d41586-022-03810-5)). A man who had walked 371,091 steps in more than ten years with a Lifeward Personal Exoskeleton was refused a repair when a battery wire failed, because the unit was more than five years old; the maker helped only after press coverage ([Sherwood 2024](https://pirg.org/articles/when-medical-device-companies-withdraw-support-from-patients/)). The problem is common enough to have a consensus definition: abandonment includes failing to give reasonable medical, technical or financial support before the end of a device’s labeled lifetime ([Okun et al. 2024](https://doi.org/10.1001/jamanetworkopen.2024.8654)).

**What these cases share is a single point of dependency.** The part the user relies on reaches everything else through an interface that only one company can build, program or repair. A communication standard does not repair an implant, and the devices in this paper are input devices, not implants. But the implant field is reaching for the remedy this paper proposes for input devices: pacemaker makers have voluntarily kept their parts interchangeable across companies since the early 1990s, and in a 2021 survey 86% of surgeons who implant neurostimulators backed standard connectors ([Drew 2022](https://doi.org/10.1038/d41586-022-03810-5)). Assistive input already has two proofs that it works. One switch plug fits the nineteen 3.5 mm ports of the Xbox Adaptive Controller[^3], the four of the PlayStation Access controller and the sixteen of the HORI Flex (Sources). And in 2018 Microsoft, working with Apple and others in the USB Implementers Forum, announced a HID standard for braille displays, “removing the need for braille devices to have custom software and drivers created for a particular operating system” ([Microsoft 2018](https://blogs.microsoft.com/on-the-issues/2018/05/31/technology-sector-collaborates-to-develop-hid-standard-for-braille-displays/)).

**Our own bench shows the cost at small scale.** We build both ends, and a new pairing has still cost us engineering wherever no standard covered it. Our Sip-N-Puff[^4] turns breath pressure into rotary-encoder and button signals. Its switch outputs plug straight into an Xbox Adaptive Controller, because the controller takes 3.5 mm switch jacks. Over USB it presents as a HID keyboard, a mouse or both, set by a text file on the device, so a computer that knows nothing about assistive devices sees a keyboard or mouse it already understands. The T-Rex Talker[^5] has run with it over USB, tested at two events in 2026. I2C between the two has been tested only briefly, with a register protocol of our own. We plan to build an MVP hat with the Sip-N-Puff soon and to test it beyond “it worked on the test computer”, then to implement the proposed standard and run a full test under it. For a Pimoroni Tufty 2350 badge[^6], which we use to demonstrate our assistive devices and where standards can really help (it runs a port of our game Bunny Feeding Frenzy[^7]), the cap-mounted Sip-N-Puff unit needed new firmware to act as an I2C target and pass key presses to the badge. The pairings that ride an existing standard, the 3.5 mm switch jack and USB, needed no new protocol; the I2C ones were engineering. That is the cost inside one lab, where the same people control both ends. A user, a family, a clinic or a school cannot pay it, and once a maker is gone nobody can. Under the standard in this paper the Sip-N-Puff presents one HID description on every transport it has, and the badge, the Talker, an UNO Q or a PC reads it with the same host library (Implementation by transport). A device that describes itself in a standard every host already reads keeps working with hosts its maker never saw.

## Design criteria

We will attempt to comply with existing standards wherever possible, so that our users can use assistive input devices transparently on normal tools: a PC, phone, tablet or console treats each device as one it already knows. For USB devices we adopt USB HID outright. Each device maps into it: Chordasaurus[^8] is a HID keyboard. A device with more than one use maps into the class its configuration selects: the Sip-N-Puff configured to send keyboard equivalents shows up as a HID keyboard, and with its configuration file changed to mouse mode it shows up as a HID mouse. HID is also the existing standard we learn from wherever a transport or a device type has none of its own.

- **Basis:** the USB HID class and Usage Tables (HUT 1.7). The same descriptor and reports already travel over Bluetooth LE (HID over GATT), I2C (HID over I2C) and SPI (HID over SPI). Adopted in the author’s HID standard of Dec 15, HID-BASIS.md (Appendices A and B).
- **Why it is good:** no driver to write or maintain on any host; operating systems, screen readers and games already understand the classes; existing HID test tools work; the report descriptor is a self-description any host can parse.
- **Why it helps our users:** a device works the first time it is plugged in, on someone else’s computer, in a school or a clinic, with nothing to install. Changing input method as needs change does not mean starting over (Appendix E). Our devices win on usability, not on lock-in.
- **Black box:** each device resolves its own input and output internally and presents an easily integrated, ideally existing, standard device with announced inputs and outputs. Chord schemes, gestures, calibration, segments and coils stay inside (Appendices C and E).
- **Expansion by configuration:** when a device gains a function, especially one that changes how it presents, as the Sip-N-Puff’s keyboard and mouse modes do, the new function is switched on by a configuration change, and the configuration decides how the device identifies itself to the world. Until its configuration is changed the device keeps its earlier identity, so a host that already worked with it keeps working: expansion by configuration keeps backward compatibility. A change that alters the descriptor also takes a new configuration ID, so a host reads the new description (HID-BASIS §1 rule 9, §3). Where this does not make sense for a device, its variants are separate devices, separate part numbers in effect, each identifying itself as what it is.
- **Configuration in human-readable text files:** we strongly advocate that a device’s configuration lives in a human-readable text file. Some devices will need external software or an interface to reach and change it; most of our current devices run [CircuitPython](https://circuitpython.org/)[^9] and show up as a drive when plugged into a computer, so the file opens in any text editor (HID-BASIS §1 rule 10).
- **Full keyboards and fixed keys:** a device that produces full keyboard output uses the standard HID keyboard definition. That covers chord keyboards and any device that acts as the user’s interface to a computer: a Sip-N-Puff user connected to a computer may send virtually anything. A device with a few fixed keys lists exactly those keys instead: an extra-large button pad might send only up, down, left, right, space and enter (Discussion; HID-BASIS open point 27).

## The standard in the USB realm

A USB assistive device is a HID device. Its report descriptor announces every input and output: which standard collections it has, their usages, ranges and report IDs. The host reads it at enumeration and needs nothing else to use the device. Figure 3 shows the three tiers: what crosses the interface and what the host learns at each.

![Three rows. Tier 0: a contact closes and opens, and the host learns nothing. Tier 1: a standard report, and the host learns the eight standard actions, the pointer and typed keys. Tier 2: the HID report descriptor and the description records, and the host learns the unique ID, configuration ID, labels and layout.](figures/fig-tiers.png)

Figure 3. Tiers. What crosses the interface, and what the host learns, at each tier. A host gets as much as the interface can carry, and never less than Tier 0.

- **Standard collections first:** each function appears as the standard collection a host already knows (see Standard HID devices we look like). A boot keyboard or boot mouse interface keeps it working in a BIOS or on a minimal host.
- **Records only for what HID cannot say:** the unique ID (also the USB serial number), labels, keyboard layout (where HID’s own layout usages do not fit; see Discussion) and settings travel as feature reports, as in DESCRIPTOR.md (Appendix A).
- **Optional parts are absent from the descriptor,** not present and silent (Appendix C).
- **Settings live on the device** and travel with the user: calibration, timing thresholds, mouse or joystick presentation (Appendix D).
- **Standard default, custom mapping as the fallback (proposed):** a device ships presenting the standard profile for its type. A user-editable mapping to other standard devices, such as the Sip-N-Puff’s text file of keyboard keys and mouse actions, stays as an enhancement for hosts that do not follow the standard (Appendix E).
- **Contact closures stay Tier 0:** 3.5 mm jacks and digital lines carry no identity, so the Xbox Adaptive Controller and switch interfaces keep working (Appendix F, Tiers of conformance).

## Carrying it to other transports

Every other transport carries the same thing: the HID report descriptor, then input, output and feature reports with the same bytes. A receiver that parses HID from USB parses it from every transport; only the wrapper changes (Figure 4).

![A device on the left sends the same five things through one of seven wrappers, USB, Bluetooth LE, I2C, SPI, UART or USB serial, Ethernet and Wi-Fi, and CAN, to a host on the right. A separate lane carries contact closures from a 3.5 mm jack.](figures/fig-transports.png)

Figure 4. One device, many transports. The same HID report descriptor and reports travel on every transport; only the wrapper changes. Contact closures carry no identity (Tier 0).

- **Where a HID transport exists, use it:** HID over GATT on Bluetooth LE, and HID over I2C, which uses an interrupt line (below). HID over SPI is covered by a pledge (Discussion: HID data on I2C and SPI).
- **I2C interrupt, optional but encouraged:** an I2C device should have an interrupt pin that it drives whenever it has new input, so the host does not have to poll every device on the bus. The pin sits on a second connector on the same bus: beside the 4-pin Qwiic connector[^10], on which the device works by polling alone, it adds a 5-pin JST-SH connector, 1.0 mm pitch, with the interrupt, in the pin order of [Arduino’s ESLOV](https://blog.arduino.cc/2016/09/28/eslov-is-the-amazing-new-iot-invention-kit-from-arduino/) connector, but with 3.3 V on pin 1 where ESLOV has 5 V (3.3 V, INT, SCL, SDA, GND)[^11]. The 5-pin connector must be keyed: its 3.3 V and ground are the two end pins, so a reversed plug swaps them and could do significant damage, unlike Qwiic, where the two sit side by side (Figure 5). Chaining I2C connectors from one device to the next is encouraged. A Qwiic-only device complies, and so does a host that only polls, such as our Tufty 2350 badge. The 5-pin connector is optional but encouraged, and is proposed for full or future compliance (HID-BASIS §6). Full compliance on I2C would then mean Microsoft’s HID over I2C, which needs this interrupt line (Discussion: HID data on I2C and SPI).
- **I2C at 3.3 V (proposed):** a compliant device uses 3.3 V logic on I2C, and the system is purely 3.3 V: neither connector carries 5 V. Modern electronics is 3.3 V, and carrying 5 V logic costs more than it is worth. Where it can, a device should also be 5 V tolerant, so that a 5 V host cannot destroy it[^12] (HID-BASIS §6).
- **I2C discovery (proposed):** HID over I2C does not discover itself. An operating-system host has to be told a device’s address, its descriptor register and its interrupt line, in a devicetree or an ACPI table, so it suits devices built into a host. For the I2C devices in this standard the host scans the address block, starts discovery on every device it finds, and scans again on every wake from sleep and whenever a device drops off the bus. What happens when a device drops off, is added or comes back needs analysis and testing (HID-BASIS §6, open point 19).
- **I2C addresses are scarce:** I2C has only 128 seven-bit addresses, some of them reserved, and address conflicts between parts are common. That is part of why this standard brings in the J1939 idea of a unique ID with an address that can change (Appendix F; I2C-ADDRESSES.md).
- **5 V power (proposed, open for discussion):** 5 V tolerance is there to keep a device from being damaged, not to power other parts. A device that needs 5 V from its host may need a different connector, and for it USB is strongly recommended. If you have a device that needs 5 V and cannot be attached by USB, contact us: we will devise a USB adapter that carries what this standard needs and talks to the existing device (HID-BASIS §6, open point 25). On the standard ESLOV connector pin 1 is 5 V, where our 5-pin connector has 3.3 V. That is a conflict that needs discussion (HID-BASIS open point 30).
- **USB where feasible (open for discussion):** I2C may prove less robust than assistive devices need; it has no hot-plug signal of its own. So we propose USB wherever it is feasible, and I2C where it is not. This needs discussion (open point 19).
- **Where none exists, or the host is small:** a byte stream (UART, TCP over Ethernet or Wi-Fi, CAN multi-frame) carries a framed stream: the device sends its descriptor when asked (H?), then each report as a frame with length, report ID and CRC-8. On I2C, draft 0.2 does this with the OIR commands H, G and O for hosts without a HID-over-I2C stack (Appendix C); we now propose Microsoft’s HID over I2C in their place (Discussion: HID data on I2C and SPI).
- **Self-description in an arbitrary stream:** because the descriptor comes first, a receiver learns any device’s inputs and outputs from the stream itself, whatever carries it.
- Per-transport details are under Implementation by transport.

![A device with two connectors. Qwiic: 1 GND, 2 3V3, 3 SDA, 4 SCL. A 5-pin connector in the ESLOV pin order: 1 3V3, 2 INT, 3 SCL, 4 SDA, 5 GND. SDA, SCL and GND are joined. A note says the 5-pin connector must be keyed, because its 3.3 V and ground are the two end pins and a reversed plug would swap them.](figures/fig-i2c-connectors.png)

Figure 5. Two connectors on one 3.3 V I2C bus (proposed). The 4-pin Qwiic connector works by polling; the 5-pin connector, in the ESLOV pin order with 3.3 V on pin 1, adds the interrupt and must be keyed.

## Standard HID devices we look like

Where a device can look like one of these, it does, and a device with several functions combines several collections (Appendices C and D).

| Standard device | HID usage | Our devices that use it |
|---|---|---|
| Keyboard (boot) | Generic Desktop 0x01, Keyboard 0x06; Keyboard page 0x07 | Chordasaurus (chord and braille keys), Talker passing phrases up, sound input in keyboard mode, Sip-N-Puff by its key mapping |
| Mouse (boot) | Generic Desktop 0x01, Mouse 0x02 | Eye and head trackers, the braille display’s joystick, Sip-N-Puff as a pointer, two sliders as a pointer |
| Joystick or gamepad | Generic Desktop 0x01, Joystick 0x04 or Game Pad 0x05; Slider 0x36, Dial 0x37 | Sip-N-Puff for games, slider and dial controllers |
| Braille display and braille keyboard | Braille page 0x41 | Chordasaurus (braille-keyboard collection beside its keyboard), the modular braille display[^13] (cells, routing keys, pan, rocker) |
| Character display | Auxiliary Display page 0x14 | Small text screens as text terminals (Appendix C) |
| Eye and head tracker | Eye and Head Trackers page 0x12 | UNO Q eye and head tracking[^14] |
| Haptics | Haptics page 0x0E | Chordasaurus feedback (proposed, Appendix E) |
| Battery | Generic Device Controls page 0x06, Battery Strength 0x20 | Battery devices (proposed, Appendix E) |
| Assistive control | Generic Desktop 0x01, Assistive Control 0x10 | Candidate top-level collection. HUT 1.7 defines it as an application collection for a manual control or cursor device made of buttons or a pointing control (Appendix F) |

Speech units have no HID class.

## Discussion

- **Identity and setup:** HID says what a device does, not who it is or how it is set up, so the unique ID, labels, layout and settings travel as records (Appendix A).
- **Screen-reader support, as we found it (open for discussion, needs investigation):** Apple platforms read the Braille page from iOS 12 and macOS 10.14. NVDA reads it from 2021.3. Narrator supports HID braille displays over USB and Bluetooth, by Microsoft’s account of December 2026. Android’s TalkBack gained HID braille in 2025, first on the Galaxy S25 and then on Android 15 devices. The maker of JAWS has said it will support HID braille displays; we have not confirmed the version that does. BRLTTY has a generic HID braille driver in its source tree; the release that ships it is not confirmed. Eight years after the HID braille standard was announced, support still differs from platform to platform, which demonstrates the need for this standard and for testing against it. A keys-only braille descriptor still needs a test (Appendices A and H).
- **No HID class yet:** speech output, emotion, overlay IDs and tactile arrays use records or the T command until a class fits (Appendices C and E).
- **Small hosts:** small microcontroller hosts often have no general HID report-descriptor parser (our assessment, not surveyed); the fixed 8-byte OIR core gives them the eight standard actions without one (Appendix F).
- **Many identical devices:** several units of one type on one host are told apart by unique ID and given roles by the host, not by a different key mapping in each unit. A user with many pneumatic switches is the test case, and the I2C block of four addresses is too small for it (Appendix E).
- **The best standard first, then our own devices:** a standard should aim for the best design it can, and its authors then bring their own devices into line. For us that will be a new revision of devices that have not been mass-produced, each I2C device moving to the Qwiic and 5-pin interrupt pair, once this proposal has been through review; others may well improve it, so no boards are being changed yet. Where bringing an existing device into line is not feasible, the standard’s provisions for existing devices (polling over Qwiic, Tier 0) keep it usable, and the difference shows what the standard adds.
- **Speech units and screen readers (open):** speech units have no HID class. Proposed for now: a speech unit identifies itself as a serial text device, over USB a CDC-ACM serial port and otherwise a UART, that speaks each UTF-8 line it receives, with the OIR T command on I2C. Its ? and ?? replies and its display record (kind 3, speech) say that it is a speech unit, so a host needs no vendor driver (HID-BASIS §4; Appendix C). A screen reader is host software, not a USB device, so it cannot itself be the class a speech unit names. A later HID route is worth studying, the one braille displays took: the USB-IF adopted a HID Braille Display page (0x41), developed by Microsoft, Apple and others, and screen readers have been adopting it one at a time (Screen-reader support, above). The page even carries Screen Reader Control (0x06) and Screen Reader Identifier (0x07) usages.[^15] A speech unit is the spoken counterpart of that braille display, so a speech page modeled on it, requested from the USB-IF, could one day make speech units plug and play in the same way. We need to understand how screen readers use the braille page, and what they expect of a speech synthesizer, more fully before committing to that; until then the serial text device is the proposal (HID-BASIS open point 18).
- **What this is:** a proposal for a standard. A standard is a lot of work, and we do not know everything about USB; what we are good at is designing communication protocols. Input is welcome from everyone, especially USB, HID and protocol experts, through the [contact form on tssfaa.com](https://tssfaa.com/contact.html) or by email to [main@tssfaa.com](mailto:main@tssfaa.com).
- **Safety scope:** by default, every device under this standard is not for safety-critical control. The standard was first aimed at open-source developers and makers, who do not have the resources to build such devices reasonably. We propose a later extension for devices that are intended for safety-critical control. It would require every part of the chain to meet FDA or other regulatory requirements, and its scope is beyond this paper. We are familiar with what that requires, and we will investigate a safety-critical subset or superset of this standard when it becomes meaningful. We also see the need for a compliance-grade standards document once this one has been reviewed, as resources and priorities allow (HID-BASIS §1 rule 11, open point 24).
- **Privacy of the unique ID (open for discussion):** we propose that the unique ID is the microcontroller’s own ID, unchanged. It is permanent, and every host can read it, as the USB serial number among other places. So it can be used to recognize a device, and through it a person, from one host to the next. Implementers and users should know this. Whether to offer a derived or resettable ID is open (HID-BASIS §3, open point 20).
- **Locked-down systems (open for discussion):** schools, clinics and workplaces often block USB drives and unknown devices, so a device cannot always be configured from the computer it is used with. The choices there are dedicated, isolated devices, or custom devices that work with several configuration channels. One example is an assistive-device configuration device with USB, I2C, SPI, Ethernet and other ports, used to retrieve, back up and update a device’s configuration and to download any logs this standard defines (open point 21).
- **Log files (proposed, open for discussion):** the standard should define log files. Logs can be necessary for adjusting a device to its user and are useful for improving it. Logging that relates to how a device is used must be opt-in, or disclosed every time. The format should be human-readable, probably CSV, unless the device does not have the onboard storage for it; a device without enough room should add an EEPROM so that its logs can be human-readable (HID-BASIS §1 rule 12, open point 22).
- **Standard profiles (open for discussion):** configuration IDs 0x4000 to 0x40FF are reserved for standard profiles, and none is defined yet. We do not want to build profiles into our current devices and then change them all as the standard is revised and amended, so the first profiles are up for discussion before any device adopts one (open point 23).
- **Keyboard layout (open point):** HID already has usages for a keyboard’s physical layout and for a language tag, in the extended keyboard attributes on the Consumer page. We propose to use them where they fit before a layout record (0x0D) is defined; they are still to be checked against HUT 1.7 (HID-BASIS open point 7).
- **Key lists, full keyboards and fixed keys (proposed, open for discussion):** HID already lets a device list the keys it can send. The report descriptor names each key, and a host reads it when the device connects. We propose two cases. A device that produces full keyboard output uses the standard keyboard definition, which declares the whole range of keys: a chord keyboard, or any device that acts as the user’s interface to a computer, such as a Sip-N-Puff. A device with a few fixed keys lists exactly those keys, so that a host knows them from the descriptor alone: an extra-large button pad might send only up, down, left, right, space and enter. Still to settle: a fixed-key device that also keeps a boot keyboard, where the list needs a second report or a description record; key labels, for which HID has string items that Windows’ parser reports ([Microsoft Learn](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/button-capability-arrays)) and Linux’s ignores ([kernel source](https://github.com/torvalds/linux/blob/master/drivers/hid/hid-core.c)); and which usage page a keypad uses (HID-BASIS open point 27).
- **Default mappings (proposed, open for discussion):** a device should do something useful on any host before anyone configures anything. We propose default mappings for common device shapes (a D-pad, a button array, a needs board), so that a device and a host can each assume what the other does, with no configuration on either side (Appendix I; MAPPING.md §6; HID-BASIS open point 28).
- **Group pizza toppings (working name; proposed, open for discussion):** a host and a plugged-in device can each work with more than one standard. Today the plugged-in device simply presents as one of them, for example a mouse. We propose a protocol for the two to exchange what they can do. So instead of saying “I want pepperoni”, I would say “I want pepperoni, or mushroom, or veggie”, and so would the host. Each side gives a list of the mappings it accepts or knows, in its order of preference, and the two settle on the highest-ranking one that both have. The lists are weighted, and by default the assistive input device’s weights are the greater, because it is the key interface point of the user experience. Example: a host says it understands mouse, trackpad, gamepad, joystick and keyboard; a connected assistive input device can present as gamepad, mouse, trackpad and keyboard; so gamepad is selected: it is first on the device’s list among those the host understands, and the device’s weights are the greater by default. Two things are important. The choice has to be consistent, so that the user’s experience does not change. And any assistive input device has to be configurable not to present certain interfaces, because some are not comfortable for the user: the author loves flight-stick controls, and all his kids prefer gamepad controls. This probably should be its own standard, and its usefulness extends well past assistive devices. The name comes from game nights in college: once we collected everyone’s “please” and “heck no” toppings first, we could order a pizza in ten minutes; before that, the pizza place closed while we were still deciding what to order. Still to settle: how the weights are set, stated and combined; whose weights are the greater when neither side is an assistive input device; how a host’s list reaches a device, since a USB host does not say what it understands and a device declares its interfaces before it knows the host; what a device presents to a host that does not take part, which should be its default mapping; and how this fits with configuration, which today decides how a device identifies itself (Design criteria, expansion by configuration; HID-BASIS open point 29).
- **HID data on I2C and SPI (proposed, open for discussion):** we use existing standards wherever possible. One exists for HID on I2C: Microsoft’s HID over I2C protocol, version 1.0, which Microsoft has made free to implement under its Community Promise. So we propose that a device that carries HID descriptors and reports over I2C uses that protocol, and that our own OIR commands for the same job (H, G and O) are withdrawn if this is adopted. The fixed 8-byte OIR core report stays for small hosts that poll. The protocol expects an interrupt line, which is what the 5-pin connector adds. A host can also poll it ([Voronova 2024](https://hackaday.com/2024/04/17/human-interfacing-devices-hid-over-i2c/)); whether a device without the interrupt line may use it is still to settle. A host with an operating system has to be told where the device is ([Microsoft Learn](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/plug-and-play-support-and-power-management)), so hot-plugging and several devices on one bus need work. For SPI we make a pledge: if an intellectual-property problem turns up with HID over SPI, we will solve it with an interface board that takes SPI to USB or I2C (HID-BASIS open point 26).
- **SPI and CAN framing (open for discussion):** both can in principle be done the same ways as I2C. On CAN the options are CAN XL, whose frames carry up to 2,048 bytes ([CAN in Automation](https://www.can-cia.org/can-knowledge/can-xl)), so that a report or a whole description fits in one frame; a start and stop scheme over several frames; or an enhanced scheme that sends the data length and “message x of N”. CAN XL parts are still new, so which CAN generation a device may assume is part of the question (HID-BASIS §1 rule 4 and open point 8).

## Related work

Wherever possible this standard embraces existing standards instead of adding to them; what belongs on this list is open for discussion. ISO/IEC 13066 sets requirements for interoperability between information technology and assistive technology, centered on accessibility APIs, so it works at the level of software and the operating system, not of the wire. The closest precedent we have found is the General Input Device Emulating Interface (GIDEI) proposal from the Trace R&D Center: SerialKeys software followed it so that an AAC device could operate a computer through a serial port. Makers Making Change (Neil Squire Society) publishes open assistive input designs, among them the LipSync and the OpenAT joysticks, with USB HID and 3.5 mm outputs. Phone and tablet operating systems offer switch access (Android Switch Access, Apple Switch Control), which takes its switches as keyboard keys or switch-interface buttons (as we understand it; to verify). Each of these covers one link. None lets a device describe itself, on every interface it has, to a host that has never met it, which is the gap this proposal addresses (Appendix F, Formal and de facto standards; docs/related-standards.md in the repository).

## Relation to ISO/IEEE 11073-20601

This paper argues for standards in devices, so ignoring a standard that already exists in a neighboring field would be a disservice to that argument. IEEE 11073-20601 is that standard, and our reference is its 2026 edition, IEEE Std 11073-20601-2026. It carries measurements from personal health devices (agents such as scales, blood-pressure meters and glucose meters) to a manager, which passes them on to a health record ([Huang et al. 2020](https://doi.org/10.2196/22000)). It is not an input-device protocol, so this standard does not implement it and claims no conformance to it. It borrows one mechanism and keeps a few choices aligned, so that a device which later has to cross into 11073 conformance has nothing here to undo in its identifiers or in how hosts cache its description.

- **Borrowed:** the device announces a 16-bit configuration ID. A host that already holds that device’s description starts at once; one that does not asks for it once and keeps it under the device’s unique ID and configuration ID (Appendix F). From the 2026 edition we also borrow the configuration change: a device that switches mode takes the matching configuration ID and tells the host, which reads the description again, as an 11073 agent releases with the reason configuration-changed and associates again with its new ID. A host that cannot use a configuration says so and the device may offer another, as the 11073 manager does with configuration-rejected, new in the 2026 edition (HID-BASIS §3).
- **Kept aligned on purpose:** every configuration ID this standard uses lies in the 11073 extended range, 0x4000 to 0x7FFF, so a device keeps its ID when it crosses into 11073. Our standard profiles take 0x4000 to 0x40FF, device-specific IDs take 0x4100 to 0x7FFF, and 0x0000 is reserved. 11073 gives 0x0001 to 0x3FFF to its device specializations, 100 IDs each, and reserves 0x8000 to 0xFFFF, so we use neither (IEEE 11073-20601-2026, 7.4.3.6 and A.8). As 11073 requires, a device never reuses an ID for a different description. The unique ID is 64 bits, the size of the 11073 System-Id, but a System-Id must be an IEEE EUI-64 with an OUI from the IEEE Registration Authority (Table 3). A microcontroller’s unique ID is not one, so a device that needs 11073 conformance carries a registered EUI-64 in the same field.
- **Not implemented:** the association procedure, the message encoding (MDER, which is big-endian; little-endian stays locked for everything except messages for 11073 compliance), the measurement object model, the nomenclature and the device specializations. A device that needs 11073 conformance adds these as a separate profile beside this standard.
- **Where it is likely to matter:** a host that reports use or health observations into a health record, or a device that is also a health device (our assessment). That link sits upstream of the host, not between an input device and its host. 11073 names aging independently among its domains (1.3), which is where the Talker’s eldercare path would meet it.
- **Our copy:** we bought IEEE Std 11073-20601-2026 (approved Sep 25, 2026, published Nov 13, 2026, a revision of the 2019 edition), because a paper about the need for standards should be checked against the one that already exists. It is our reference edition, licensed for our own use, and checking against it is our due diligence. This section was checked against it on Dec 19, 2026 (Appendix H).
- **When you need your own copy:** to claim 11073 conformance, to build the health-record link above, or to check this section yourself. Nobody needs it to implement this standard.

## Implementation by transport

The core information is the same on every transport:

1. The HID report descriptor: the announced inputs and outputs.
2. Input reports: keys, buttons, axes, pointer.
3. Output reports: braille cells, text, LEDs, haptics.
4. Feature reports and records: unique ID, labels, layout, settings.
5. An event signal (interrupt line or notification), so a device meant for events is not polled (Appendix C).

How each transport wraps it:

| Transport | Wrapper | Discovery and identity | Events | Status |
|---|---|---|---|---|
| USB | HID class | Enumeration; serial number = unique ID | Interrupt endpoint | Adopt |
| Bluetooth LE | HID over GATT | Bonding; unique ID in the Device Information service | Notifications | Adopt; off by default (Appendix C) |
| I2C | Microsoft’s HID over I2C for HID descriptors and reports (proposed); the 8-byte OIR core report for small hosts that poll (Figure 6); OIR H, G and O under review | The host scans the address block 0x64 to 0x67, and again on wake and when a device drops off (proposed); unique ID record | Optional interrupt pin on a keyed 5-pin connector, in the ESLOV pin order at 3.3 V, beside the Qwiic port; polling over Qwiic is compliant | OIR draft; HID over I2C for built-in devices, since its host needs a devicetree or ACPI entry |
| SPI | To define; if an IP problem turns up, an interface board takes SPI to USB or I2C (our pledge, Discussion) | Chip select | Interrupt line | To define |
| UART or USB serial | Framed stream: H? for the descriptor, then reports with length, report ID and CRC-8; text ? and ?? lines | Point to point | The device sends unprompted | To define |
| Ethernet and Wi-Fi | The same framed stream over TCP (proposed); USB/IP as a way to carry a USB HID device whole | Discovery by mDNS (proposed); unique ID in the stream | The device pushes reports | To define |
| CAN | 8-byte frames, multi-frame for the descriptor | J1939-81 style address claim with the 64-bit unique ID in place of the NAME | Broadcast frames | To define |
| 3.5 mm jack and digital lines | Contact closure or quadrature | None (Tier 0) | The line itself | Adopted |

![Eight byte cells: byte 0 version and counter, byte 1 actions held, byte 2 actions pressed, bytes 3 and 4 X, bytes 5 and 6 Y, byte 7 flags. Below, the eight action bits and the eight flag bits.](figures/fig-core-report.png)

Figure 6. The OIR core report. Every I2C device answers a plain read of 8 bytes: version and counter, actions held, actions pressed, X, Y and flags.

**One device, many transports.** A device such as Chordasaurus has USB, I2C, SPI, Ethernet, Bluetooth and Wi-Fi. Whichever interface is selected, it wraps the same descriptor and reports, and the receiving library hands the application the same objects, so the receiver works the same on every transport.

**Test:** connect two devices, one acting as the host, and run the same session over each transport in turn. The descriptor the host reads and the reports it receives should match across transports. This becomes a conformance check on the HIL tester[^16] (Appendix D).

## Appendix A: Carried into the standard (draft 0.2)

| Dec 11 decision | Where it is now |
|---|---|
| Tiers 0, 1, 2; Tier 0 silent, no identification burst | HID-BASIS §2 |
| Three roles: assistive device, host, tester | HID-BASIS §2 |
| Phrases are keystrokes; Talker and Chordasaurus are hosts; Open Board Format (OBF) export[^17] | HID-BASIS §2 |
| Mandatory 64-bit unique ID; USB serial number = unique ID; hosts match by ID, never name | HID-BASIS §3; DESCRIPTOR.md record 0x0A |
| IEEE 11073-20601 configuration ID pattern (0x0001 to 0x3FFF standard, 0x4000 to 0x7FFF device) and host caching; ranges moved on Dec 19 to standard profiles 0x4000 to 0x40FF and device-specific 0x4100 to 0x7FFF | HID-BASIS §3; DESCRIPTOR.md record 0x0C (caching now covers the HID descriptor too) |
| Little-endian locked (except 11073 compliance messages) | HID-BASIS §5 |
| CRC-8 (0x07, SMBus PEC) on every record, seeded with the command byte; CAN uses its own CRC | HID-BASIS §5; OIR-I2C.md §8 (H, G replies) |
| 32-byte single transfer for the primary configuration | HID-BASIS §5 (32-byte windows) |
| Serial ? and ?? lines | HID-BASIS §5; DESCRIPTOR.md §5 (now beside H?, G, O, R) |
| SPI: same records as I2C, mode 0, 1 MHz; HID over SPI as reference | HID-BASIS §1 rule 4 (to define) |
| CAN: 8-byte pages, 29-bit IDs, J1939-81 style address claim with the 64-bit unique ID in place of the NAME | HID-BASIS §1 rule 4 (to define) |
| Pull-ups installed as-is, removable; ten devices per bus; clock stretching ≤ 1 ms | HID-BASIS §6; OIR-I2C.md §3 |
| I2C block 0x64 to 0x67; addressing by unique ID; automatic assignment deferred; one-at-a-time fallback; one scheme with CAN | Unchanged in I2C-ADDRESSES.md; HID-BASIS §6 |
| Assistive keyboards declare layout and key labels | HID-BASIS §4; DESCRIPTOR.md record 0x0D (to define) |
| Braille: test a keys-only HID braille descriptor on VoiceOver; check NVDA and BRLTTY | HID-BASIS §4, open point 9 |
| Assistive Control usage 0x10 as candidate top-level collection | HID-BASIS §4 |
| Eye and head tracker page 0x12 confirmed | docs/device-inventory.md §1 |
| Open points: events, STOP gap rule, configuration ID placement, framing | HID-BASIS §8 |

## Appendix B: Superseded by the Dec 15 HID standard

| Dec 11 decision | Replaced by |
|---|---|
| The Tier 2 configuration bundle (TLV records) is the device’s self-description | The HID report descriptor is the main description; the records carry only what HID cannot say (HID-BASIS §1 rule 5, §3) |
| Switches record: up to 16 logical switches, each with a default HID usage and label | Buttons and usages in the HID descriptor; labels stay in the gesture label record (DESCRIPTOR.md 0x04) |
| Analog channels record: kind (raw, relative, absolute), signed, minimum, maximum, rate | HID descriptor items: usage, logical minimum and maximum, relative or absolute flag; raw values with no usage are open point 10 |
| Analog page letter V on OIR (moved from A) | HID input reports read with G carry analog values; no separate analog page |
| Where to put switches beyond the eight actions in the OIR report (item 7 of the Dec 11 list) | HID input reports read with G; the 8-byte core keeps the eight actions |
| HID over I2C only for a device inside a PC or single-board computer; the UNO Q microcontroller reads OIR | HID over I2C offered to any OS host, including UNO Q hosts and the braille kit; small hosts still use OIR (HID-BASIS §1 rules 4, 7) |
| Chordasaurus sends a HID keyboard by default, Braille page 0x41 only as an optional upstream profile | Boot keyboard plus a Braille-page braille-keyboard collection beside it (HID-BASIS §4); the VoiceOver test is carried |
| UART: ?? returns the whole description as the way to learn a device | H? returns the HID descriptor; ?? returns only the records |

Still open from this review and not yet placed: the COBS binary option for UART, the address pool beyond four addresses and the assign command’s format (items 13 and 14 of the Dec 11 list in Appendix F). COBS is HID-BASIS open point 8; the two address questions are in I2C-ADDRESSES.md §5 and §6.

## Appendix C: Added from the braille display work (Dec 15 to 17)

The modular braille display (open_braille_display_pcb) was the first device designed under the HID standard, and the first output device. What it added to the standard:

| Insight | Where it is now |
|---|---|
| HID is the basis of every interface: one descriptor, the same report bytes on USB, BLE, HID over I2C, OIR (`H`, `G`, `O`) and serial | HID-BASIS §1 rules 1, 4, 5 |
| Black box: hosts see effects (cells, positions, actions, pointer), never mechanisms (segments, coils, encoders); mechanism detail is optional | HID-BASIS §1 rule 3 |
| Optional parts are absent from the descriptor, not present and silent | HID-BASIS §1 rule 2 |
| A stick or head pointer comes up as a mouse or a joystick, by a device setting; mouse proposed as default | HID-BASIS §1 rule 6; open point 13 |
| Text terminal class: braille displays (Braille page 0x41: cells, routing keys, pan, rocker, joystick controls), character displays (Auxiliary Display page 0x14), speech units (serial and `T`) | HID-BASIS §4, Text terminals |
| Navigation mode (screen reader attached) and input mode (arrows, Enter, mouse) for the same controls | HID-BASIS §4; open point 12 |
| Profile bit 6 Text terminal; records 0x0E display and 0x0F positions (segments only as optional detail) | DESCRIPTOR.md §2.2, §3 |
| OIR: core flag bit 6 output busy; info block byte 5 bit 4 text output; optional `T` command | OIR-I2C.md §4, §8 |
| Devices meant for events are wired first; BLE HID three-state, off by default | HID-BASIS §1 rule 8 |
| HID over I2C needs an interrupt line, which STEMMA QT lacks; the braille kit puts it on its 2x5 host header (settled on Dec 19: every I2C device adds a 5-pin ESLOV connector with the interrupt beside its Qwiic port, HID-BASIS §6) | HID-BASIS open point 3 |
| Inventory of our repositories (18 on Dec 19, 2026, and growing, on some days daily) against existing HID standards, and the compliance pull requests to open after review | docs/device-inventory.md |
| Report ID numbering across devices (1 to 9 class collections, 0x10 to 0x12 description) | HID-BASIS open point 14 |

## Appendix D: Added from the slider input work (Dec 16 to 17)

The slider input idea (Dec 16 and 17) adds a new kind of device: a position control, prototyped from the Slider Board[^18], the slider CAN simulator built for the Jay Leno 1914 Detroit Electric dash bring-up, paired with a big button, a rubber chicken or a Sip-N-Puff to replace a mouse or joystick. What it added to the standard:

| Insight | Where it is now |
|---|---|
| Sliders and dials use Generic Desktop Slider 0x36 and Dial 0x37, absolute, in a joystick collection; two sliders as a pointer use X and Y | HID-BASIS §4 Sliders; MAPPING.md §3 |
| A position device offers its axis, a mouse or joystick (by position or by rate), or actions only, by a device setting; a single slider defaults to the axis | HID-BASIS §1 rule 6, §4 Sliders; open point 13 |
| A slider turns its position into actions itself, as a pointer does: zones with hysteresis step UP and DOWN, and a commit (dwell, release, end stop or input jack) is SELECT; on the OIR core it reports on X with Y = 0 | HID-BASIS §4 Sliders; OIR-I2C.md §5, §6 |
| Calibration, filter, rate limit, zones and commit method are settings on the device and travel with the user; the host sees the calibrated result | HID-BASIS §4 Sliders; open point 16 |
| Hosts compose one control from several devices (axis from a slider, click from a switch), matched by unique ID; a device can compose for itself with a 3.5 mm switch input jack | HID-BASIS §2; DESCRIPTOR.md record 0x08 bit 7 (proposed); open point 17 |
| Input method bit 11, slider or dial | DESCRIPTOR.md record 0x03 (proposed) |
| The tester sends synthetic input traces (tremor, jerk, drift) to test host filtering and commit logic | HID-BASIS §2; docs/device-inventory.md (Magic-Debugging-Device) |
| The Slider Board as the first one-axis device; its vehicle CAN messages are not this standard’s CAN framing | docs/device-inventory.md §2 |

## Appendix E: Proposed from other projects (Dec 17 scan)

A scan on Dec 17 of the saved notes from the other project chats (memory and project notes, not the chats themselves) for insights and examples the standard does not cover yet. None of these is in the repository; each is a proposal for review. The last three rows were added on Dec 18 from the author’s notes on the Sip-N-Puff. Every row follows the black-box rule (HID-BASIS §1 rule 3): each device resolves its own input and output internally and presents an easily integrated, ideally existing, standard device with announced inputs and outputs. Where a row conflicts with the Dec 16 and later decisions above, those decisions win.

| Insight | Proposed for |
|---|---|
| Chord schemes stay inside the device. Ordered Chords (key order, keys held while traversing), Perkins Chords and any hybrid are resolved by the device, which presents a standard keyboard, plus the Braille-page braille-keyboard collection, with announced keys. Chord order and hold state never reach the standard. (From: Chordasaurus chord-tree testing (Ordered and Perkins Chords).) | HID-BASIS §1 rule 3, black box; nothing added to open point 1 |
| Single-switch timing gestures (press, double press, press-and-hold, release; T-Rex Talker: short press speaks, long press drills) are interpreted on the device, as the slider’s commit is, and leave it as standard actions or keys; the timing thresholds are device settings. Only a Tier 0 contact closure, which has no logic, leaves timing to the host. (From: Rubber Chicken Challenge[^19]; T-Rex Talker.) | HID-BASIS §1 rule 3; §4 device settings |
| Standard profiles from real layouts: 4x2 buttons + encoder, 3x2 + encoder, encoder only, touch, touch + encoders, four corners + Back + Home + encoder. Candidates for the first standard configuration IDs (0x4000 to 0x40FF), and the basis of Categorically Obvious[^20]’s “try before you buy” button set. (From: T-Rex Talker control layouts; Categorically Obvious.) | HID-BASIS §3, standard profiles |
| One device, two identities by mode. The sound input device is either a keyboard (matched patterns, such as a pitched whistle, become keys) or analog channels from its DSP (volume, pitch). This generalizes mouse-or-joystick: a device setting picks which class collection the descriptor carries. (From: audio_as_input[^21].) | HID-BASIS §1 rule 6; open point 13 |
| Sound features as analog values: volume and dominant frequency need usages and units. The HUT 1.7 page list has no audio-analysis page; the nearest are the Sensors page (0x20) and the Consumer page volume controls, so pitch needs a vendor usage or a Sensors-page mapping (Sensors page not read in full). (From: audio_as_input.) | Open point 10, raw values |
| Output acknowledgment. The Watch sends phrase IDs to the phone and needs a STARTED acknowledgment because a missed alert is a safety problem. It falls back in three tiers (phone speech, watch alert and display, display only), with BLE HID keyboard as the zero-install fallback. Text terminals and speech units should acknowledge output (started, done, failed), beyond the busy flag. (From: T-Rex Talker Watch[^22].) | HID-BASIS §4 Text terminals; OIR flag bit 6 |
| First speech units: the ElderCare speech co-processor[^23] (RP2350, eSpeak-ng and neural TTS; the main processor streams recorded clips over I2S; the co-processor owns the amplifier) and the ESP32-S3/P4 Piper speech add-on[^24]. Stated target: 2 s from power to speech. (From: ElderCare speech co-processor; Esp32_p4_TTS.) | HID-BASIS §4, speech units |
| Emotion with the message: a phrase may carry an emotion, for a body-language robot or emotion images on screens. Proposed: an optional emotion field on text-terminal output and on Tier 2 phrase events; plain keyboards drop it. (From: Emotion in Motion (Emotisaurus)[^25]; emotion-in-AAC proposal.) | HID-BASIS §4; new open point |
| Overlay ID. ToF picture boards carry a QR code that names the board and loads its cell-to-picture map. A device whose labels depend on a printed overlay or keyguard should report an overlay ID, so the host loads the right labels. (From: ToF picture-board concept.) | DESCRIPTOR.md record 0x04; new open point |
| Identity without a microcontroller. Every MDD PCB has an ID EEPROM spot, and the Fruit Jam daughterboard[^26] notes proposed one too. Daughterboards and passive accessories can carry their unique ID and records in an EEPROM, as Raspberry Pi HATs do. (From: MDD; FruitJam2AssitiveIO notes.) | HID-BASIS §3; DESCRIPTOR.md |
| Quadrature is Tier 0 too. The Sip-N-Puff turns breath into rotary-encoder and button signals for the Talker and the XAC, and its XAC jacks go on a snap-off strip. Tier 0 legacy outputs include encoder emulation, not only closures. (From: Sip-N-Puff.) | Tiers of conformance, Tier 0 |
| Both sides of the bus. The Sip-N-Puff gets an I2C target port beside its controller port (“I2C in and out”), and the Talker MVP[^27] an I2C output. A device that is also a host needs a second port, or a rule for being controller and target on one bus. (From: Sip-N-Puff; Talker MVP.) | HID-BASIS §2 roles; I2C bus electrical |
| Swap the input, keep the user. T-Rex Talker Adaptive[^28] keeps one core unit through the whole progression, with inputs plugging in, because each step down must not feel like starting over. The host keeps phrases and settings when the input device changes and maps the new one by profile. (From: T-Rex Talker Adaptive (ElderCare, ALS).) | HID-BASIS §2 composition; goal statement |
| Battery and sleep. The Watch, Chordasaurus, the Talker MVP and the Sip-N-Puff run on batteries with deep sleep and wake pins. The standard has no battery level (Generic Device Controls page 0x06, Battery Strength 0x20) and no wake rule (the interrupt line doubles as wake; host polling keeps a device awake). (From: Talker Watch; Chordasaurus (braille keypad v2 notes); Sip-N-Puff MVP; merged AssistiveBase board.) | HID-BASIS §1 rule 8; new open point |
| Fail safe on stale input. A powered chair driven by a Sip-N-Puff or joystick must treat lost or stale input as neutral, with parents choosing the supervision setup. Proposed: a heartbeat or report age from the device, and a host rule to fail safe. (From: MakeGood power chair[^29].) | New open point; Gotchas |
| Haptics as output. Chordasaurus has programmable haptic feedback and a training mode. Host-commanded haptics could use the HID Haptics page (0x0E) beside the feedback record. (From: Chordasaurus, v2 notes and training mode.) | DESCRIPTOR.md feedback record; HID-BASIS §4 |
| Tactile arrays: the planned servo pin-array display, built from modules joined edge to edge, is an output class beyond braille cells. Like the braille segments, it reports module count and geometry and hides the servos. (From: Tactile visualizer idea.) | HID-BASIS §4, future class |
| Out of scope, noted. StimMesh (a masterless nRF24 mesh between stim devices) has no host, so device-to-device play sits outside this standard. Smart-home and printer control (Home Assistant and MQTT, Snapmaker U1 voice) are host applications, not device interfaces. (From: StimMesh; smart home; Snapmaker U1.) | Orphan concepts |
| Standard default, custom mapping as the fallback. Over USB the Sip-N-Puff is set by a text file on the device to send HID keyboard keys, mouse actions or both, so a host that knows nothing about assistive devices sees an ordinary keyboard or mouse. Proposed: every device ships presenting the standard profile for its type, and the user-editable mapping to other standard devices is kept as an enhancement for hosts that do not follow the standard. The Sip-N-Puff’s default usages for sip and puff are still to be chosen. (From: the author, Dec 18; Sip-N-Puff.) | HID-BASIS §3, standard profiles; §4 device settings |
| Several identical devices on one host. Two Sip-N-Puffs on one host are told apart today by giving each unit different keys in its text file. An application receives every keyboard as one stream of keys, so it cannot tell which unit sent a key (our assessment). Under the standard, identical units present the same default, and the host tells them apart by unique ID and gives each a role and a label, with no per-unit setup. For a host that does not follow the standard, the per-unit mapping stays, or a host-role device such as the Talker reads the units and presents one keyboard upstream. (From: the author, Dec 18; Sip-N-Puff.) | Unique ID and labels (Appendix A); role assignment in the host library; new open point |
| Many pneumatic switches. The same pressure unit behind a bellows or air cushion, in place of the mouth tube, becomes a soft switch placed wherever the user can press it, and one user may have many. The standard has to hold up with many identical units. The I2C block has four addresses (0x64 to 0x67) against ten devices per bus, so this case needs the deferred automatic assignment by unique ID. A device carries up to 16 logical switches as proposed, so many switches can also be one multi-channel device. Many identical units on one hub or bus becomes a conformance test on the HIL tester. (From: the author, Dec 18; Sip-N-Puff.) | Address pool and address assignment (Appendix F, To be reviewed); HIL conformance tests |

## Appendix F: The Dec 11 review (draft 2)

The review as it stood on Dec 11, kept as the record behind the standard. Appendices A and B say which of its decisions were carried into HID-BASIS.md and which were superseded.

### Bottom line

No existing standard lets an assistive device describe itself to a host it has never met, over every common interface. So we adopt the existing standards at each edge and define one umbrella, the **Open Input Electronic Signaling Standards** (the working title at the time; repository: mkadie/Standards-For-Assistive-Devices), that carries the same meaning and the same self-description over USB, Bluetooth LE, I2C, SPI, UART and CAN.

- **Goal:** any assistive device, on any of these interfaces, can be queried and used by a host whose driver was written before the device existed. Example: the Sip-N-Puff plugged into the UNO Q by USB, I2C or SPI just works.
- **Input model:** every core input reduces to N logical switches plus a few analog values, all integers. Phrases are series of keystrokes built from switches; hosts such as the Talker and Chordasaurus can pass them up to another host.
- **Self-description:** taken from the configuration negotiation of ISO/IEEE 11073-20601. The device announces a configuration ID; a host that knows the ID starts at once; a host that does not asks for the configuration bundle once and keeps it.
- **Identity:** every assistive device has a 64-bit unique ID. An address is only a mailbox that can change, as in SAE J1939.
- **Wire rules:** little-endian everywhere, CRC-8 (the SMBus PEC polynomial) on every record, and on I2C the address block 0x64 to 0x67 with default 0x64.
- **Contact closures (3.5 mm jack, digital I/O):** Tier 0. They carry no identity, by design, so the Xbox Adaptive Controller (XAC) and switch interfaces keep working.
- **Formal accessibility standards:** none to implement. Parts 1 to 6 of ISO/IEC 24752 are withdrawn and only Part 8 (2018) is still current, ISO 9999 is a classification, and IEEE 11073 is a pattern to follow rather than a protocol to implement.

### Roles

Every product in the ecosystem has one of three roles at a time.

| Role | What it is | Examples |
|---|---|---|
| Assistive device | Produces input. Follows this standard on every interface it has. All our assistive devices will move to it as soon as it is fixed. | Sip-N-Puff, switch box, eye or head tracker, chord keys, assistive keyboards |
| Host | Uses assistive devices and gets a reference library. May pass input up to a further host, acting as an assistive device to it. | T-Rex Talker, Chordasaurus, UNO Q, Ventuno Q, Tufty badge, PC |
| Tester | Neither device nor host. Runs the host software to plug assistive devices in and verify them against the standard. | HIL tester (MDD) |

### Tiers of conformance

A host gets as much as the interface can carry, and never less than Tier 0.

| Tier | Interfaces | What the host learns | Works with |
|---|---|---|---|
| 0: contact closure | 3.5 mm jack, digital I/O lines | Nothing. The user picks the profile on the host (which switch means what). | XAC, Sony Access controller, Hori Flex, every switch interface |
| 1: standard report | USB or BLE HID keyboard, mouse, gamepad; the OIR core read on I2C | The eight standard actions, pointer, typed keys | Any PC, phone or tablet; any OIR host |
| 2: described | Any two-way interface | The configuration bundle: switches with their default keys and labels, analog channels with their kind and range, unique ID | Our hosts and anyone using the reference library |

We looked at sending an identification burst over the digital lines at power-up. It is rejected: an XAC or switch interface would read the burst as presses. Tier 0 stays silent, and identification travels only on a data port. A device that has both offers its closures as a legacy output beside the data port.

### How IEEE 11073 fits

IEEE Std 11073-20601-2026 (the Optimized Exchange Protocol, our reference edition; it revises the 2019 edition that ISO/IEEE 11073-20601:2022 adopted) is the application profile for personal health devices. Its domain is health telemetry such as scales and glucose meters, and its ASN.1 encoding and object model are too heavy for a CircuitPython target. Its connection model solves our exact problem, so we adopt the pattern and cite the standard.

- **Agent and manager** are our assistive device and host.
- **Standard and extended configurations.** In 11073-20601 the agent names a configuration ID when it connects. A manager that recognizes the ID starts at once; one that does not has the agent send its configuration report first, then keeps it. Standard configuration IDs (0x0001 to 0x3FFF) are fixed by the 11073-104zz device specializations, 100 IDs each; extended ones (0x4000 to 0x7FFF) are chosen by the device and never reused for a different configuration.
- **What we take:** a 16-bit configuration ID, every value inside the 11073 extended range. IDs 0x4000 to 0x40FF are standard profiles published here (one switch, two switch, four-way, pointer, keys). IDs 0x4100 to 0x7FFF are device-specific and change whenever the bundle changes. The host caches each bundle under the device’s unique ID and configuration ID.
- **What we leave out:** the MDER encoding, the object model and nomenclature codes, and the association state machine.
- **Related:** ISO/IEEE 11073-10471:2024 (independent living activity hub) normalizes binary sensors, including a personal emergency response button, for a manager. It is the nearest 11073 relative of a switch, but it is for monitoring, not input. Reference only.

11073 documents are sold by ISO and IEEE. This standard cites them and copies none of their text.

### One meaning, every interface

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

- **USB:** the UNO Q’s Linux side sees a keyboard at once (Tier 1). The library reads the feature reports through hidraw for Tier 2.
- **I2C:** the UNO Q’s microcontroller (STM32U585) checks 0x64 to 0x67, reads the core report, then the description, and passes the input to the Linux side over the board’s MCU-to-Linux link.
- **SPI:** the same calls, with a chip-select pin in place of the address.

### The core input model

Every core input reduces to N logical switches plus a few analog values, all expressed as integers.

- **Standard actions:** the eight OIR actions (UP, DOWN, LEFT, RIGHT, SELECT, BACK, HOME, AUX), each defined by its USB HID usage in MAPPING.md. A host that knows only these works with every assistive device.
- **Logical switches:** proposed up to 16 per device. Chordasaurus’s keys need 9 (dots 1 to 8 and space). The bundle gives each switch its default HID usage and a label, so a host can map it without knowing the device.
- **Analog channels:** 8-bit or 16-bit integers. Each channel declares its kind in the bundle: raw (a direct input such as breath pressure), relative (mouse counts), or absolute screen coordinates (with the screen width and height). It also declares signed or unsigned, minimum, maximum and update rate.
- **Phrases:** a phrase is a series of keystrokes, which are switch events mapped to keys. The Talker and Chordasaurus are hosts that build phrases and can send them up to another host as a keyboard or as Tier 2 key events.
- **Content files:** Talker phrase sets also export as Open Board Format (.obf and .obz) so other AAC apps can open them. OBF is a de facto file format, not a wire protocol.

#### Configuration bundle (Tier 2)

The bundle is the DESCRIPTOR.md record list (type, length, value; unknown types skipped) with these records added.

| Record | Size | Content |
|---|---|---|
| Configuration ID (new) | 2 bytes | 0x4000 to 0x40FF standard profile, 0x4100 to 0x7FFF device-specific, 0x0000 reserved (IEEE 11073-20601 pattern) |
| Unique ID (exists as 0x0A, becomes mandatory) | 8 bytes | 64-bit ID from the microcontroller’s unique ID; the same value is the USB serial number |
| Switches (new) | 1 + 5 bytes per switch | Count N; for each switch the default HID usage page and usage ID (2 + 2 bytes), then a 1-byte label index |
| Analog channels (new) | 8 bytes per channel, 12 with screen size | Width (8 or 16), signed flag, kind (raw, relative, absolute screen), minimum, maximum, update rate; screen width and height for absolute |
| Keyboard layout (new) | 2 bytes | The layout the keycaps are printed for, for assistive keyboards |
| Existing records | as defined | Name, profiles, input methods, gesture labels, pointer, keys, feedback, interfaces, IDs, configuration hint |

### Wire rules for every interface

- **Byte order:** little-endian for every multi-byte integer, locked, with no flag, except messages sent for compliance with IEEE 11073-20601, which use its MDER encoding and so are big-endian. Bit 0 is the least significant bit, and bitmaps start at bit 0 of the first byte. This matches USB HID, the OIR draft, J1939 data fields, and the RP2350 and STM32 microcontrollers.
- **CRC-8:** polynomial 0x07, initial value 0 (the SMBus PEC), already used by OIR and DESCRIPTOR.md. Check value: the CRC of the ASCII string 123456789 is 0xF4. Proposed: start the CRC with the page or command byte the host asked for, so a reply from the wrong page fails the check.
- **CAN exception:** a classic CAN frame’s 8 data bytes are full, so CAN’s own CRC stands in for CRC-8 there.
- **Integers only:** no floating point on the wire.
- **Configuration packet:** one standardized packet on every protocol, little-endian, length still to be fixed. Plan: keep the primary configuration within one 32-byte I2C transfer (the classic Arduino AVR Wire buffer and the SMBus 2.0 block limit), so no protocol has to split it; anything longer goes in the optional records. Classic CAN (8-byte frames) and Bluetooth LE before MTU negotiation (20-byte payloads) still have to split it.

### Addressing: the unique ID is the identity, the address is a mailbox

As in J1939, a device is known by its 64-bit ID and its address may change. A host keeps a table from unique ID to address and refers to assistive devices by ID.

- **I2C:** block 0x64 to 0x67, default 0x64 (the author’s decision, Dec 4, 2026, in I2C-ADDRESSES.md). Up to four devices by hardware jumpers, or any legal address set by the host with the A command (unlock key, inverse, CRC-8; armed for 10 s after power-up or while the user holds an input). The device shows its address at power-up.
- **Automatic assignment on I2C (set and forget):** proposed, pending approval. An unassigned device answers at the default address 0x64 with its 64-bit unique ID and a CRC-8. The host sends the new address in a command that repeats that ID, so only the device with that ID takes it. The device stores the address in non-volatile memory and keeps it from then on, and the host keeps a lookup table from ID to address. This is the J1939 commanded-address idea carried over to I2C.
- **Collisions:** I2C arbitration is defined only between controllers. Targets that answer the same read at the same time are not arbitrated: the open-drain bus delivers the bitwise AND of their bytes, and no target notices. So the host detects it. The CRC-8 fails on about 255 of 256 collisions; when it passes, the ID read is either one device’s real ID (assigned correctly) or matches no device (the command is ignored and the host retries). After a failed assignment, each unassigned device switches its target off for a delay derived from its unique ID before answering again, so the devices separate. Several timing methods based on serial numbers, from earlier work, are candidates; they will be written up, codified and tested only if the standard advances and dynamic IDs on I2C are approved. SMBus ARP instead has each target watch SDA while it sends and drop out when it loses a bit, which needs hardware support that CircuitPython’s I2CTarget API does not offer (its documentation lists no arbitration or ARP support).
- **One at a time:** the alternative to dynamic IDs. A device gets its address before it joins a multi-device bus: it is plugged in alone, given its address (A command or identify-by-pressing), and keeps it. In systems that mix SPI, USB, UART and CAN this may be the better choice.
- **CAN:** J1939-81 style address claim with the unique ID as the NAME; the lower NAME keeps the address. A true J1939 NAME has assigned fields (an 11-bit manufacturer code, a 21-bit identity number and function fields), so this borrows the mechanism and does not claim J1939 conformance. CAN shares the address problem with I2C, so both use one scheme: the same unique ID, the same commanded-address idea and the same one-at-a-time fallback.
- **USB:** the host’s enumeration assigns the address. The serial-number string is the unique ID, so two Sip-N-Puffs on one hub for the Rubber Chicken Challenge stay apart (udev rules by serial number).
- **SPI and UART:** chip select is the mailbox on SPI; UART is point to point.

### I2C bus electrical

Follow the existing Qwiic and STEMMA QT practice from Adafruit and SparkFun rather than invent a rule.

- **Connector and speed:** JST-SH 4-pin (GND, 3.3 V, SDA, SCL), 3.3 V logic, 100 kHz default. Qwiic fixes 3.3 V; STEMMA QT allows 3 to 5 V on power and logic, so a device must tolerate 5 V on a STEMMA QT port or be marked 3.3 V only.
- **Pull-ups:** every assistive device installs its pull-ups as-is (Adafruit breakouts such as the TMP119 board carry 10 kΩ), on a cut jumper or solder bridge so they are easy to remove if needed. At 3.3 V the combined pull-up must stay above about 970 Ω (the I2C specification’s 3 mA sink current at 0.4 V), so ten 10 kΩ boards on one bus is the limit, and ten assistive devices on one bus is plenty. For 100 kHz rise time the combined value must also stay below about 11.8 kΩ at 100 pF of bus capacitance, 5.9 kΩ at 200 pF, or 2.95 kΩ at 400 pF, so one 10 kΩ board alone suits only short cables.
- **Decision:** OIR-I2C.md section 3 (a device adds no pull-ups) changes to match: install as-is, removable.

### Host side

#### HID keyboards send key positions

A USB HID keyboard reports usage IDs, which name key positions as labeled on a US layout. The host’s layout setting turns positions into characters. The HID descriptor has a country-code byte, but keyboards usually send 0. (Added Dec 19: HID also has extended keyboard attribute usages, for the physical layout and a language tag, on the Consumer page; this review missed them. See Discussion, Keyboard layout.) So an assistive keyboard plugged into a host set to another layout types the wrong characters, and its user may have to relearn it.

- **Proposed rule:** an assistive keyboard follows this standard too. Its Tier 2 bundle declares its layout and key labels, so our hosts map each key by meaning.
- **Plain HID keyboards** stay Tier 1. The host maps them with a layout the user chooses.
- **Upstream:** when our host types phrases into a PC as a keyboard, it needs the PC’s layout as a setting.

#### Chordasaurus and braille, re-evaluated

Chordasaurus is a host. Its own chord keys are a core input of 9 logical switches. It translates chords itself and sends keystrokes upstream as a HID keyboard by default. The HID Braille page (0x41) becomes an optional upstream profile for screen-reader users: VoiceOver then does the translation, but only while VoiceOver is running, and a keys-only descriptor with no braille cells still needs a test. NVDA has supported the HID Braille specification since version 2021.3. The BRLTTY source tree has a generic HID braille driver; the release that ships it is not confirmed.

#### HID Assistive Control usage

The HID Usage Tables list Generic Desktop usage 0x10, Assistive Control. It is a candidate for the top-level collection of a Tier 2 device’s vendor interface, so that operating systems could recognize an assistive device. HUT 1.7 (section 4.1) defines it as an application collection: “A manual control or cursor device. An assistive control device may consist of buttons or a pointing input control to communicate.”

### Formal and de facto standards

The standards we checked, with their status on Dec 11, 2026.

| Standard | Status | What it is | Use to us |
|---|---|---|---|
| USB HID Usage Tables 1.7 | Current | Usage pages and IDs | Baseline meaning for every action and key |
| HID over I2C 1.0 (Microsoft) | Current, Windows 8 and later | HID reports on I2C plus an interrupt line | Only for a device that sits inside a PC or single-board computer |
| HID over SPI 1.0 (Microsoft) | Current, Windows 11 | HID on SPI; no CRC | Reference for our SPI framing |
| HID over GATT Profile 1.1 | Current | HID over Bluetooth LE | Wireless devices |
| IEEE Std 11073-20601-2026 | Current (published Nov 13, 2026; revises the 2019 edition, which ISO/IEEE 11073-20601:2022 adopted); our reference edition | Personal health device exchange protocol | Configuration negotiation pattern adopted |
| ISO/IEEE 11073-10471:2024 | Current, edition 2 | Activity hub for binary sensors | Reference only |
| SAE J1939-81 | Current | CAN network management: 64-bit NAME, address claim | CAN addressing model |
| SMBus 3.3.1 ARP; MIPI I3C dynamic addressing | Current | Dynamic I2C address assignment | Model for later automatic assignment |
| ISO/IEC 24752 parts 1 to 6 (Universal Remote Console) | Withdrawn: Part 3 in 2016, Parts 1, 2, 4, 5 and 6 in 2021. Part 8:2018 is still current (confirmed 2023) | XML target and socket descriptions | None to implement; cite Parts 1 to 6 as withdrawn. Part 8 is a user interface resource framework by its title (not read) |
| ISO 9999:2022, edition 7 | Published, to be revised; ISO/AWI 9999 in development | Classification of assistive products | Grant and catalog wording only |
| Open Board Format | De facto, from CoughDrop | AAC board files | Phrase-set export |
| 3.5 mm switch jack | De facto convention | A switch contact on a 3.5 mm mono plug; a stereo plug carries two switches (normally open, wired tip to sleeve: Adafruit’s guide to DIY adaptive game controllers states it for the Xbox Adaptive Controller’s ports) | Tier 0 |

### Gotchas

These are hardware or host problems. The standard notes them; it does not solve them.

- **Clock stretching:** OIR says a device should not stretch more than 1 ms. Bench lesson: a device that stretched 5 to 15 ms per read cut a game from about 40 to about 22 frames per second. Raspberry Pi’s Broadcom (BCM28xx) I2C hardware does not handle clock stretching well, so the device must have its report ready before the host asks.
- **Closures:** sources that are logically equivalent can be physically very different. An opto-MOSFET is isolated and works either way round; an open-drain output needs a shared ground and the right polarity.
- **Pull-up stacking:** see I2C bus electrical.
- **UNO Q USB:** the UNO Q has one USB-C port, so a camera plus an assistive device needs a hub.
- **CircuitPython I2CTarget:** after changing the address, hard-reset the device (bench, Dec 4: after soft reloads the cap answered at 0x66). Repeated-start reads hit an RP2 I2CTarget bug (adafruit/circuitpython issue 9232: is_restarted is not set on RP2040; a fix is not confirmed). Automatic assignment moves a device without a reset, so it must re-create the I2CTarget cleanly (deinit, then a new object) and be tested on hardware.
- **Classic CAN:** no room for CRC-8 in an 8-byte page.
- **Keyboard layout:** a layout mismatch on any host garbles typed text.

**STOP between write and read.** With one controller per bus the risk is zero. With two, a page select from the second controller can land in the gap and the first controller reads the wrong page. The what-if below assumes the first controller polls at 50 Hz.

| Second controller’s writes | Gap | Wrong-page reads | Per hour | Undetected with page-seeded CRC-8 |
|---|---|---|---|---|
| 20 per second | 20 µs | 0.04 % | 72 | about 0.3 |
| 20 per second | 100 µs | 0.2 % | 360 | about 1.4 |
| 100 per second | 100 µs | 1.0 % | 1,791 | about 7 |
| 100 per second | 500 µs | 4.9 % | 8,779 | about 34 |

### To be reviewed

1. **Events:** how a host reads events (pop-on-read queue, or the held and pressed latches in the OIR core). Come back to. (Dec 20: open; HID-BASIS open point 2.)
2. **STOP gap:** confirm that it is a host rule (one controller per bus) and adopt the page-seeded CRC-8. (Dec 20: the CRC seeded with the command byte is in HID-BASIS §5; the STOP rule is still open.)
3. **Commands:** R, Z and C, and also I, A, D and U, need their meaning, acknowledgement and scope (common or device) evaluated. (Dec 20: open; a device should now answer U, OIR-I2C §8.)
4. **Page letters:** proposal: keep ASCII letters, upper case for common pages, lower case for device pages, and write them as characters in the spec. Draft 1 used A for an analog page, which clashes with OIR’s A (set address), so analog values move to V. That I is 0x49 (the Seesaw address)[^30] and A is 0x41 (the Braille page) is only a coincidence. (Dec 20: not taken up since; open.)
5. **Configuration packet:** one standardized configuration packet, locked to little-endian, length still to be decided. Reserve the largest single I2C message we can count on (proposed 32 bytes) and fit the primary configuration in it, on every protocol. (Dec 20: little-endian is locked and the primary configuration fits one 32-byte window, HID-BASIS §5.)
6. **Pull-ups:** decided: pull-ups installed as-is and easy to remove; ten devices per bus is the limit. OIR-I2C.md section 3 still to be changed to match. (Dec 20: done; OIR-I2C §3 says so.)
7. **Switches beyond the eight actions:** how many, and where in the OIR report (bytes 13 and 14 hold device diagnostics today). (Dec 20: carried by HID input reports; how they are read on I2C is HID-BASIS open point 26.)
8. **Configuration ID and unique ID:** as records, or inside the 16-byte core. (Dec 20: both are records and the unique ID is mandatory; the place of the configuration ID is HID-BASIS open point 6.)
9. **CRC on CAN.** (Dec 20: the frame’s own CRC stands in, HID-BASIS §5; the framing is HID-BASIS open point 8.)
10. **Assistive Control usage (0x10):** definition read on Dec 18 (see HID Assistive Control usage); whether to use it is still to decide. (Dec 20: open; it is the candidate collection, HID-BASIS §4.)
11. **Braille:** test a keys-only HID braille descriptor on VoiceOver and NVDA; confirm which BRLTTY release ships its HID driver. (Dec 20: open; HID-BASIS open points 9 and 11.)
12. **Framing:** SPI and UART details; CAN identifiers. (Dec 20: the serial lines are in HID-BASIS §5; SPI and CAN are open point 8.)
13. **Address pool:** the decided block has four addresses (0x64 to 0x67), but up to ten devices may share a bus. With 0x64 kept for unassigned devices, the host needs a fixed list of further addresses to hand out, because I2C-ADDRESSES.md section 4 forbids hosts probing outside the block. (Dec 20: open; HID-BASIS open point 31.)
14. **Address assignment (I2C and CAN):** deferred. Several options based on serial numbers exist from earlier work; they will be elaborated, codified and tested if the standard goes further in adoption and dynamic IDs on I2C are approved. Decide then between dynamic assignment and one-at-a-time setup before a device joins a multi-device system; the latter may suit systems that mix SPI, USB, UART and CAN. CAN and I2C share the problem, so one scheme covers both. The assign command’s format (unlock key, unique ID, new address, CRC-8) is open too. (Dec 20: still deferred; I2C-ADDRESSES §6.)
15. **Draft 1 against the repository:** draft 1’s register sketch (pages I, E and A at 0x42) is replaced by OIR draft 0.1 (0x64, core report). The decisions here still need to go into the repository as draft 0.2. (Dec 20: done; draft 0.2 was merged on Dec 19.)

### Orphan concepts left for later review

- **Phrase shelf:** one of the eight shelves of the Talker’s phrase library, one shelf per finger (defined Dec 20). Draft 1 used the term (export one Talker phrase shelf as .obz, an Open Board Format package) without defining it.

### Deliverables if we go ahead

- [x] Move this draft’s decisions into the repository as draft 0.2 (INTERFACES, OIR-I2C, DESCRIPTOR, I2C-ADDRESSES): done, draft 0.2 was merged on Dec 19
- [ ] Add the configuration ID, switch, analog channel and layout records; make the unique ID mandatory
- [ ] Move the Sip-N-Puff to OIR version 2 at 0x64, with its unique ID as the USB serial number
- [ ] Host library with one API: CircuitPython (Talker, badge, UNO Q microcontroller) and Python with hidraw (UNO Q Linux side)
- [ ] Conformance checks on the HIL tester: CRC, byte order, record lengths, address change
- [ ] Define the SPI, UART and CAN framing
- [ ] Export one Talker phrase set as an Open Board Format package (.obz) and test-import it in an OBF app

## Appendix G: History

Each round of notes and decisions, oldest first. The same rounds are the commits of docs/communication-standards-review.md in the repository.

- **Dec 4, 2026:** the I2C address block 0x64 to 0x67, default 0x64, decided by the author (I2C-ADDRESSES.md).
- **Dec 6, 2026, draft 1:** survey of device-to-host, accessory-bus and formal standards; a register sketch at 0x42 (ID, Events and Analog pages) generalized from the Sip-N-Puff target protocol.
- **Dec 9, 2026:** moved to Google Docs and opened for comments.
- **Dec 11, 2026, review of draft 1:** corrections: IEEE 11073 does define a wire protocol (for health devices); OBF is de facto, not formal; every part of ISO/IEC 24752 is withdrawn; microcontrollers lack a ready-made HID-over-I2C host stack rather than being unable to read it; the eye and head tracker page 0x12 is confirmed.
- **Dec 11, 2026, draft 2:** one umbrella over USB, Bluetooth LE, I2C, SPI, UART and CAN; the IEEE 11073-20601 configuration pattern adopted; three roles (assistive device, host, tester); every core input is N logical switches plus analog integers; phrases are keystrokes, and the Talker and Chordasaurus are hosts; little-endian locked; CRC-8 on every record; a mandatory 64-bit unique ID; the decided block 0x64 to 0x67 replaces 0x42; contact closures carry no identity; assistive keyboards follow the standard; the Braille page becomes an optional upstream profile.
- **Dec 11, 2026, decisions round 2:** a standardized configuration packet, little-endian, length to be decided, aiming at one 32-byte I2C transfer; pull-ups installed as-is and easy to remove, ten devices per bus; set-and-forget automatic I2C assignment by unique ID proposed; I2C targets are not arbitrated, so the host detects collisions by CRC.
- **Dec 11, 2026, decisions round 3:** dynamic I2C IDs pending approval, with the serial-number timing methods deferred until then; one-at-a-time setup added as the alternative; CAN and I2C share the address problem and one scheme.
- **Dec 11, 2026:** this document and its revision history added to the Standards-For-Assistive-Devices repository (docs/communication-standards-review.md).
- **Dec 15, 2026:** the author’s HID standard (standards/HID-BASIS.md) supersedes this review. Decisions that add to it are carried into draft 0.2; the rest are listed under “Superseded by the Dec 15 HID standard” in the appendices.
- **Dec 17, 2026:** the braille display work merged in: text terminals, black box and optional parts, mouse or joystick, events wired first, records 0x0E and 0x0F, OIR flag bit 6 and T. Listed under “Added from the braille display work” in the appendices.
- **Dec 17, 2026:** the slider input work merged in: Slider and Dial usages, three presentations by setting, actions from zones, calibration on the device, composition across devices and the 3.5 mm switch input, synthetic traces on the tester. Listed under “Added from the slider input work” in the appendices.
- **Dec 17, 2026:** scan of the other projects’ notes: 18 proposals, among them chord schemes and single-switch timing kept inside the device, standard profiles from real control layouts, identity chosen by mode, output acknowledgment, an emotion field, overlay ID, ID EEPROMs, Tier 0 quadrature, battery and wake, fail-safe on stale input, haptics and tactile arrays. Listed under “Proposed from other projects” in the appendices; none is in the repository yet.
- **Dec 18, 2026:** source check. Every listed page was opened again and the usage numbers were read from HUT 1.7. Corrected: ISO/IEC 24752 Part 8 is still current, HID over GATT is at 1.1, SMBus is at 3.3.1, STEMMA QT allows 3 to 5 V, NVDA supports HID braille since 2021.3, and the Assistive Control definition is now quoted. Appendix H lists the corrections and what is still unconfirmed; 37 sources were added.
- **Dec 18, 2026:** “Why this matters” added ahead of Goal: the scale of need, the Argus II users left without support, the earlier Dobelle implant, other orphaned devices, shared interfaces as the remedy that has worked, and our own Sip-N-Puff pairings as the small-scale case. Nine sources added, each opened that day. Phillips and Zhao 1993 was then read in full, and its sentence now says which devices the figure covers.
- **Dec 18, 2026:** the author’s input on the Sip-N-Puff. Over USB it is set by a text file to act as a HID keyboard, a mouse or both, which “Why this matters” now says. Proposed: every device ships with a standard default and keeps custom mapping as the fallback for hosts that do not follow the standard; several identical units are told apart by unique ID; many pneumatic switches on one host is the scale case. Three rows added to Appendix E, and one point each to the USB section and the Discussion.
- **Dec 18, 2026:** the 11073-20601 configuration ID check moved from unconfirmed to partly confirmed, from an open-access paper the author supplied (Huang et al. 2020). The extended range and the caching rule are stated there; the standard range follows only by implication. One source added.
- **Dec 18, 2026:** “Relation to ISO/IEEE 11073-20601” added after the Discussion. The author decided to buy the standard and to keep this standard self-contained: one mechanism borrowed, a few choices kept aligned for devices that may need 11073 conformance later, no conformance claimed. The purchase details are still to be entered.
- **Dec 19, 2026:** checked against IEEE Std 11073-20601-2026, bought as the reference edition. Confirmed: the configuration ID ranges, caching per agent, IDs never reused. Changed: our standard profiles move to 0x4000 to 0x40FF and device-specific IDs to 0x4100 to 0x7FFF, because 11073 gives 0x0001 to 0x3FFF to its device specializations; 0x0000 reserved; the unique ID is noted as not an EUI-64 System-Id; the configuration-changed and configuration-rejected pattern borrowed for mode switches; aging independently noted as an 11073 domain. Byte order: little-endian stays locked for everything except messages for 11073 compliance, which use MDER’s big-endian order. The same changes went into HID-BASIS.md §3 and open point 5 and DESCRIPTOR.md records 0x0A and 0x0C. The review label was renamed to “Unreviewed ADHD Brain Dump post AI assistant pass”.
- **Dec 19, 2026, author review:** the author reviewed the document and answered a pre-publication review. The status note now says that this paper explains and the standards files are normative. The 5-pin interrupt connector became optional but encouraged. Proposed and opened for discussion: I2C discovery by scanning, with rescans; USB where feasible; 5 V power by USB; privacy of the unique ID; locked-down systems and a configuration device; log files; standard profiles; HID’s keyboard layout usages; and a safety scope of “not for safety-critical control”, with a later extension. Related work was added and the patent remark removed. The repository now carries this paper in a full and a lean form.
- **Dec 19, 2026, IP notes:** the author reviewed the repository’s IP notes. Proposed and open for discussion: HID descriptors and reports on I2C use the existing standard, Microsoft’s HID over I2C 1.0, in place of the OIR commands H, G and O, and a pledge covers SPI. After many continuous hours of work the author had put in some things that did not belong or were inapposite; those were moved or removed before public release. Other makers’ names are now acknowledged in footnotes, and an Acknowledgments section says who did what.
- **Dec 20, 2026, public release:** the repository was made public. It is a new repository that carries the commit history up to the release; the earlier private repository is kept as an archive.
- **Dec 20, 2026, goal and default mappings:** the author restated the goal (as much power for the user as possible, with as little frustration and as little outside help as possible) and set out the victory layers, the order of who should be able to set a device up. Proposed and open for discussion: a device that produces full keyboard output uses the standard keyboard definition, and a device with a few fixed keys lists them (HID-BASIS open point 27); and default mappings for common device shapes (Appendix I, HID-BASIS open point 28).
- **Dec 20, 2026, MSPM0 retired:** inside the T-Rex Talker, a TI MSPM0 microcontroller ran our own firmware ([mkadie/MSPM0_Seesaw](https://github.com/mkadie/MSPM0_Seesaw)), which made it act as an Adafruit Seesaw-compatible I2C I/O expander at address 0x49. It was a compatibility layer, and we outgrew it as the work grew faster than seemed plausible. Going forward we use just Seesaw. The MSPM0 was taken out of the current text: the byte-order rule, three footnotes, and the orphan concept “MSPM0 on Seesaw” (an I/O expander inside the Talker is not an assistive device, so it can stay on Seesaw). Earlier entries here and in the revision history still name it.
- **Dec 20, 2026, review of the standards files:** the author reviewed the rest of HID-BASIS and every other standards file and note in the repository (MAPPING, INTERFACES, DESCRIPTOR, OIR-I2C, I2C-ADDRESSES, the survey of related standards, the device inventory and the IP notes), and this paper’s changes since Dec 19. Each file is now labelled as reviewed and carries a revision history. Rulings: the user’s configuration wins, and a remapping stays in force across the user’s devices; presentations and profiles are chosen from weighted lists, with the assistive input device’s weights the greater by default; the 5 V on pin 1 of the standard ESLOV connector is a conflict that needs discussion, and chaining I2C connectors is encouraged; the interfaces record gets a bitmask of at least 2 bytes; a device should answer the unique-ID command U; Bluetooth HID is adopted, off by default; the I2C address pool and devices that do not comply are open (HID-BASIS open point 31). Two orphan concepts of the Dec 11 review left the list: “OBF button IDs as Watch phrase IDs” was replaced by phrases as keystrokes, and “Seesaw and Qw/ST Pad emulation” are the compatibility candidates of INTERFACES.md §6 and §6b.
- **Dec 20, 2026, draft 5:** the paper as the author reviewed it on Dec 20, with its eight figures, is draft 5 (draft 4 was the text of Dec 19). Normally-open, tip-to-sleeve switch wiring is now cited to Adafruit’s guide to DIY adaptive game controllers, which the author accepted as the source; it left the list of unconfirmed statements.

## Appendix H: Source check (Dec 18)

Every page in Sources was opened again on Dec 18, 2026, and each checkable claim was compared with a primary source. Usage page and usage numbers were read from HUT 1.7 (Tables 3.1 and 4.1, sections 4.1 and 9.2) and from Apple’s Braille HID reference. The repository files this document cites (HID-BASIS.md, DESCRIPTOR.md, OIR-I2C.md, MAPPING.md, I2C-ADDRESSES.md and docs/device-inventory.md) were not open for that check. They were checked against the repository’s main branch on Dec 19, 2026: every section, rule, record and open-point number matched, apart from the Appendix B numbering, which was corrected that day.

**Corrected on Dec 18:**

| Was | Now | Checked against |
|---|---|---|
| Every part of ISO/IEC 24752 is withdrawn (2019 to 2021) | Parts 1, 2, 4, 5 and 6 were withdrawn in 2021 and Part 3 in 2016; Part 8:2018 is current, confirmed in 2023 | ISO and IEC catalog pages |
| HID over GATT 1.0 is current | HID over GATT Profile 1.1 is the adopted version | Bluetooth SIG |
| SMBus 3.1 | SMBus 3.3.1 (Oct 20, 2024). Blocks carry up to 255 bytes in 3.x; the 32-byte limit is SMBus 2.0 and earlier | smbus.org; Linux kernel SMBus page |
| STEMMA QT treated as 3.3 V | Qwiic is 3.3 V only; STEMMA QT allows 3 to 5 V on power and logic | Adafruit; SparkFun |
| NVDA and BRLTTY HID braille support “to verify” | NVDA: since 2021.3 (Dec 2021). BRLTTY: a generic HID braille driver is in the source tree; the release that ships it is not confirmed | NV Access; BRLTTY source |
| Assistive Control (0x10) definition not read | Read: an application collection, “A manual control or cursor device” of buttons or a pointing control | HUT 1.7 section 4.1 |
| 3.5 mm jack: normally-open contact, tip to sleeve (cited to the Tapio page) | The pages confirm a 3.5 mm mono plug, and a stereo plug for two switches; none states the wiring (Dec 20: Adafruit’s guide to DIY adaptive game controllers states it for the Xbox Adaptive Controller’s ports) | AbleNet; Origin Instruments; Adafruit |
| “Adafruit typically uses 10 kΩ” (cited to the I2C guide) | The guide gives no value; individual boards state 10 kΩ pull-ups | Adafruit TMP119 pinouts |
| The unique ID is the J1939 NAME | A J1939 NAME is 64 bits with assigned fields, so ours is a J1939-style claim, not a conformant one | Kvaser; Linux kernel |
| CircuitPython I2CTarget arbitration “to verify” | The I2CTarget API documents no arbitration, collision or ARP support | CircuitPython documentation |

**Confirmed as written:** HUT 1.7 is current (Jan 26, 2026); usage pages 0x01, 0x06, 0x07, 0x0E, 0x12, 0x14, 0x20 and 0x41; Generic Desktop usages Mouse 0x02, Joystick 0x04, Gamepad 0x05, Keyboard 0x06, Assistive Control 0x10, Slider 0x36 and Dial 0x37; Battery Strength 0x20; the Braille page usages for cells, dot keys, router keys, pan, rocker and joystick; the HID 1.11 country code, boot interface and Interrupt In pipe; HID over I2C 1.0 from Windows 8, with a required interrupt; HID over SPI from Windows 11, with no CRC; IEEE Std 11073-20601-2026, the reference edition, read on Dec 19 (the configuration ID ranges, with 0x0001 to 0x3FFF allocated to the 11073-104zz device specializations and 0x8000 to 0xFFFF reserved; caching per agent by System-Id or by manufacturer, model and serial number; IDs never reused; the System-Id as an EUI-64 with an IEEE-assigned OUI; the configuration-changed and configuration-rejected release reasons; MDER’s big-endian byte order), and ISO/IEEE 11073-10471:2024 (edition 2); ISO 9999:2022 (edition 7, to be revised); the 64-bit J1939 NAME, the lower NAME winning, and the commanded address; the SMBus PEC polynomial 0x07 and the check value 0xF4 (recomputed); the pull-up limits (recomputed from UM10204 and SLVA689A) and the STOP-gap table (recomputed); the 32-byte Arduino Wire buffer; the Xbox Adaptive Controller’s nineteen 3.5 mm ports, the Access controller’s four expansion ports and the HORI Flex’s sixteen plus two; the UNO Q’s single USB-C port and STM32U585; that circuitpython issue 9232 exists; the Open Board Format’s release by CoughDrop on Jan 26, 2015; USB/IP; Multicast DNS (RFC 6762); the Device Information Service’s Serial Number String; and the Raspberry Pi HAT+ ID EEPROM.

**Still unconfirmed:**

| Claim | Why it is unconfirmed | What would settle it |
|---|---|---|
| HID over SPI is version 1.0 | Microsoft’s pages link the specification but state no version | The downloaded specification |
| Which BRLTTY release ships the generic HID braille driver | The 6.5 to 6.8 release announcements do not mention it | The BRLTTY ChangeLog |
| A keys-only braille descriptor works on VoiceOver and NVDA | Apple’s reference says input-only braille devices exist but shows no such descriptor | A bench test |
| No HUT usage fits audio pitch | Only the page list was checked | A full read of the HUT 1.7 Sensors page |
| Small microcontroller hosts lack HID report-descriptor parsers | Our assessment | A survey of CircuitPython, MicroPython, Arduino and TinyUSB host support |
| The exact license of the Open Board Format | The author reports that openboardformat.org lists the format as openly licensed (Dec 20, 2026). The license’s name and terms are not recorded here, and the specification states none for itself | The license’s name and terms, from the site |
| The default ATT_MTU of 23 (20-byte payloads) | Confirmed by a vendor article, not by the Bluetooth Core Specification itself | The Attribute Protocol section of the Core Specification |
| SAE J1939-81 is at its latest revision | SAE lists a December 2026 revision after the April 2025 one; neither text was read | SAE’s page for the December 2026 revision |
| Whether circuitpython issue 9232 is fixed | The copy of the issue page that our reader got, stored on Sep 27, 2026, does not show whether the issue is open or closed | The live issue page |
| Bench figures (clock stretching cutting a game from about 40 to about 22 frames per second; the Dec 4 address test) | From the author’s bench notes; not independently repeated | A repeat on the HIL tester |
| The stream framing over TCP, mDNS discovery and USB/IP on Ethernet and Wi-Fi | Proposals of this document, not sourced facts | Review and a prototype |

**Settled since (Dec 19 and 20):** the repository cross-references (HID-BASIS sections, records, the inventory of repositories) were checked against the main branch on Dec 19, 2026, and all match; they want a recheck after each revision of the standards files. The open-point numbers were resolved on Dec 19: Appendices A to E use the HID-BASIS §8 numbers, and the Dec 11 list in Appendix F keeps its own item numbers. The Seesaw default address 0x49 was confirmed on Dec 20 from Adafruit’s seesaw library. The .obz package was confirmed on Dec 20 from the Open Board Format specification. Normally-open, tip-to-sleeve switch wiring was confirmed on Dec 20 from Adafruit’s guide to DIY adaptive game controllers, which states it for the Xbox Adaptive Controller’s ports: only tip and sleeve are used, and a press connects them.

**Why this matters (added Dec 18):** every source for that section was opened on Dec 18, and each DOI was resolved at Crossref. Read in full: Strickland and Harris 2022, Drew 2022, Lewis and Rosenfeld 2016, Okun et al. 2024, Sherwood 2024, the WHO and UNICEF news release, the Microsoft post and the Deseret News obituary. Phillips and Zhao 1993 was read in full from the journal PDF on Dec 18, and its figures were checked on the page. Known only through another source and not read: the Global Report on Assistive Technology itself; Naumann’s memoir (2012) and Kotler’s Wired article (2002), both through Lewis and Rosenfeld; the 2021 connector survey (North et al.), through Drew. The pacemaker agreement is as Drew reports it; no standard was read. The web sources were read through an automated page reader, so check each of their figures against its source before submission. The Sip-N-Puff example comes from the author’s project notes and the Dec 4 bench notes. On Dec 18 the author described the USB text-file configuration and the two-unit setup; on Dec 19 the author described the badge’s role, a demonstration of our assistive devices and of where standards help; on Dec 19 the author also corrected the Talker statements (USB tested at two events in 2026, I2C tested briefly, an MVP hat and a full test under the standard planned). He confirmed the same day that the cap-mounted unit needed new firmware for the badge and that Chordasaurus has Ethernet.

## Appendix I: Proposed default mappings (for discussion)

Our goal is to give the user as much power as possible, with as little frustration and as little outside help as possible (Our goal). Default mappings serve the first victory layer and our aim that no configuration is required for interoperability. We propose, for discussion, that each common device shape has a default mapping, so that a device and a host can each assume what the other does, with no configuration on either side. The rows below are first stones to start the discussion (Figure 7); nothing here is decided. Whatever the defaults are, the user’s configuration wins: a user may need keys remapped, and a remapping stays in force across all of that user’s devices. The defaults apply within what the user has set (MAPPING.md §1, principle 6).

| Device shape | Control | Proposed default |
|---|---|---|
| D-pad-like device | First D-pad | The Up, Down, Left and Right arrow keys |
| D-pad-like device | Second D-pad | W, A, S and D (up, left, down, right) |
| D-pad-like device | First two buttons | Space and Enter |
| D-pad-like device | Further buttons | To settle: probably the number keys, starting with 1. Past two buttons the device has gone beyond the familiar gamepad |
| General button array (3×2 or 4×2, three or four across and two down, as on our AAC devices) | Each button | The number keys in order, starting with 1, across each row with the top row first: 1 2 3 over 4 5 6, or 1 2 3 4 over 5 6 7 8 |
| General button array | Past a certain count | It is probably a keyboard. The count is to settle |
| Fixed-mapping button array (a needs board) | Each button | The device identifies as a keyboard and sends the text that belongs to the button |

![Three pictures. A D-pad-like device: arrow keys on the first D-pad, W, A, S and D on the second, Space and Enter on two buttons, further buttons to settle. Button arrays numbered across each row: 1 2 3 over 4 5 6, and 1 2 3 4 over 5 6 7 8. A five-button needs board that types “I am thirsty”.](figures/fig-default-mappings.png)

Figure 7. Proposed default mappings for common device shapes (for discussion): a D-pad-like device, a general button array and a needs board.

Still to settle:

- **Space, Enter and the eight actions.** Today SELECT is Enter, with Space as its alternative, and BACK is Escape (MAPPING.md §2). The first two buttons above are Space and Enter. How the two fit together is open for discussion. It is a perfect example of why a written standard, open to as much feedback as possible, is good.
- **Numbered from 1.** The buttons present as number keys, and the first is 1, not 0 as some might have it. 0 may be the tenth key in a ten-key layout. The alternative, numbered HID buttons, has no limit, but a desktop does nothing with them until software listens. Open for discussion.
- **Row and column names.** {1,1}, {1,2} … {3,2} describe the device itself best and are the least useful in general, so they are not proposed.
- **Key lists.** Under the key-list proposal (Discussion), a D-pad device or a button array lists its few keys, and a needs board that types text is a full keyboard.
- **Keyboard layout.** A needs board types its text as key positions, so the text depends on the host’s keyboard layout (Appendix F, “HID keyboards send key positions”).
- **A needs board that changes with its context.** On its own a needs board has a simple function: it says “I am thirsty”, “hungry” or “tired”. Plugged into another device, such as a game console, wouldn’t it be nice if it worked as a game controller automatically? There are issues. The user must still be able to break out of the game to communicate a need or an emergency. One idea: if any key is held for 5 seconds or more, the device “disconnects” and reverts to its default needs-board function. A friendly example: a user is playing Ms. Pac-Man and gets thirsty, holds a button, uses the board to ask for water, and then holds it again to resume the game. There is a lot to think about and discuss here, and the design is not settled. A first example has five buttons in a plus: Thirsty, Hungry, Tired, Yes and No. On its own each button speaks its phrase: “I am thirsty”, “I am hungry”, “I am tired”, “Yes, please” and “No, thank you”. Plugged into a game, the middle button is SELECT and each of the others is its direction (Figure 8). Under this standard it would be a second configuration of the device (Design criteria, expansion by configuration).
- **The hold time.** The 5 seconds above is a starting number. It began as 30 seconds, pulled out of the air, which was probably too long for an emergency, especially for someone with limited strength. One key that always breaks out at once may be better. Whatever the default is, the user should be able to configure it.

![The same five-button board drawn twice. On its own, lines run from the buttons to the phrases I am thirsty, Yes please, I am tired, I am hungry and No thank you, and on to a speaker. Plugged into a game, the lines run to UP, SELECT, RIGHT, LEFT and DOWN, and on to a game cabinet. Arrows between the two show plugging in, holding any key 5 seconds to go back, and holding again to return.](figures/fig-needs-board.png)

Figure 8. One needs board, two jobs (an idea for discussion). On its own each button speaks its phrase; plugged into a game it is the controller. Any key held 5 seconds goes back to the needs board.

**Where we will take these questions.** We will take them to [Abilities Expo Los Angeles](https://www.abilities.com/los-angeles) on Jan 14 to 16, 2027. It will be our second year there. We learn a lot at these events, as we do at Open Sauce and at Maker Faires. It is so important to talk with the people who live the problems we are trying to help with; we will not say solve. Explaining what we are trying to do gets us some of the best information we have. It is rewarding, and sometimes overwhelming.

## Acknowledgments

**Who did what.** The author directed this work: the goals, the technical decisions, the choices between options and the review are his, and he is responsible for the content. An AI system, Claude (Anthropic), was used under his direction in every section of this paper and in the standards files: to find and summarize sources, to check the paper against the standards files, and to draft and edit the text from his notes and decisions.

**Names.** Other makers’ names appear here only to say what a device works with or where an idea came from, and footnotes acknowledge them where they first appear. USB and the HID specifications are the USB Implementers Forum’s, Bluetooth is the Bluetooth SIG’s, and I2C was developed by Philips Semiconductors, now NXP. All other product and company names belong to their owners.

## Sources

**Our own devices** are described in a footnote where this document first names them. Those with a public repository are linked. The others may become public later, for example once they are finished or when licensing allows.

Pages opened Dec 6 and Dec 11, 2026, and all opened again on Dec 18, when the second group below was added, plus the Standards-For-Assistive-Devices repository (OIR-I2C.md, I2C-ADDRESSES.md, DESCRIPTOR.md, INTERFACES.md, MAPPING.md) and the Badgeware_Tufty bench notes. The last nine entries were added on Dec 18 for “Why this matters”.

- [USB-IF HID page](https://usb.org/hid): HUT 1.7 current (dated Jan 26, 2026); HUTRR 118 (Haptics Expansion) and 119 (Contextual Assistance, keys for AI assistants, not accessibility) approved
- [Apple: Braille HID reference for connecting to Apple platforms](https://developer.apple.com/documentation/accessibility/braille-hid-reference-for-connecting-to-apple-platforms)
- [Microsoft: HID over I2C architecture](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/architecture-and-overview)
- [Microsoft: HID transports (HID over SPI, Windows 11)](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/hid-transports)
- [Microsoft: HID over SPI error handling (no CRC)](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/error-handling-for-spi)
- [Bluetooth SIG: HID over GATT Profile 1.0](https://www.bluetooth.com/specifications/specs/hid-over-gatt-profile-1-0/) (superseded by 1.1, listed below)
- IEEE Std 11073-20601-2026, Health Informatics, Device Interoperability, Part 20601: Personal Health Device Communication, Application Profile, Optimized Exchange Protocol (IEEE, Nov 13, 2026): our reference edition, a licensed copy read on Dec 19, 2026 (clauses 1.3, 7.4.3, 8.7, 8.8, 8.10.3, Table 3, A.8, F.3 and Annex L); the ISO entry below adopted the 2019 edition
- [ISO/IEEE 11073-20601:2022](https://www.iso.org/standard/84781.html)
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

- [USB-IF: HID Usage Tables 1.7 (PDF)](https://usb.org/sites/default/files/hut1_7.pdf): usage page list, Generic Desktop usages, the Assistive Control definition, Battery Strength, keyboard key positions
- [USB-IF: Device Class Definition for HID 1.11 (PDF)](https://www.usb.org/sites/default/files/hid1_11.pdf): country code, boot interface, Interrupt In pipe
- [USB-IF: HUTRR 119, Contextual Assistance](https://usb.org/sites/default/files/hutrr119-contextual_assistance.pdf): Consumer page keys for AI assistants; not an accessibility usage
- [hid-tools 0.12 (libevdev project), HUT data files](https://pypi.org/project/hid-tools/): second check of the usage numbers
- [Bluetooth SIG: HID over GATT Profile 1.1](https://www.bluetooth.com/specifications/specs/hid/): adopted version
- [Bluetooth SIG: Device Information Service 1.2](https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/DIS_v1.2/out/en/index-en.html): Serial Number String and System ID
- [Infineon: Maximum packet size according to MTU](https://community.infineon.com/t5/Knowledge-Base-Articles/Maximum-Packet-Size-According-to-MTU-KBA203312/ta-p/252557): notification payload is ATT_MTU minus 3
- [Microsoft: Introduction to HID over SPI](https://learn.microsoft.com/en-gb/windows-hardware/drivers/hid/hid-over-spi): links the protocol specification
- [Linux kernel: HID over I2C devicetree binding](https://kernel.org/doc/Documentation/devicetree/bindings/input/hid-over-i2c.yaml): the interrupt is a required property
- [NV Access: NVDA 2021.3 released](https://www.nvaccess.org/?p=26524): HID Braille specification support
- [BRLTTY: HID braille driver source (mirror)](https://third-party-mirror.googlesource.com/brltty/+/refs/heads/main/Drivers/Braille/HID/braille.c): generic driver reading Braille-page usages
- [ISO/IEC 24752-8:2018](https://www.iso.org/standard/70272.html): current, confirmed 2023
- [ISO/IEC 24752-5:2014 (withdrawn)](https://www.iso.org/standard/60802.html): withdrawn Mar 22, 2021
- [IEC webstore: ISO/IEC 24752-2:2014 (withdrawn)](https://webstore.iec.ch/publication/11177): withdrawn Mar 22, 2021
- [IEC webstore: ISO/IEC 24752-6:2014 (withdrawn)](https://webstore.iec.ch/publication/11181): withdrawn Mar 22, 2021
- [Egner et al., Enhanced communication protocol for ISO/IEEE 11073-20601, U.P.B. Sci. Bull. Series C 75(2), 2013](https://www.scientificbulletin.upb.ro/static/pdfs/rez682_581076.pdf): the known-or-unknown configuration procedure
- [Huang ZY, Wang Y, Wang L: ISO/IEEE 11073 Treadmill Interoperability Framework and its Test Method: Design and Implementation, JMIR Medical Informatics 8(12):e22000, 2020](https://doi.org/10.2196/22000): agents, managers and personal health records; Dev-Configuration-Id and System-Id; extended configurations 0x4000 to 0x7FFF; the configuration state is skipped when the manager knows the configuration (read in full from the PDF, Dec 18; CC BY 4.0)
- [SMBus Specification 3.3.1 (PDF)](https://smbus.org/specs/SMBus_3_3_1_20241020.pdf): PEC polynomial, 255-byte blocks, ARP arbitration, 128-bit UDID
- [Linux kernel: The SMBus protocol](https://docs.kernel.org/i2c/smbus-protocol.html): 32-byte blocks, PEC, ARP in revision 2.0
- [Linux kernel: I3C protocol](https://docs.kernel.org/6.6/driver-api/i3c/protocol.html): dynamic address assignment
- [SAE J1939/81_202504, Network Management](https://saemobilus.sae.org/standards/j193981_202504-network-management): scope; lists a December 2026 revision
- [Kvaser: SAE J1939 introduction](https://kvaser.com/?p=1134): the fields of the 64-bit NAME
- [NXP: UM10204, I2C-bus specification and user manual, rev. 7.0 (PDF)](https://www.nxp.com/docs/en/user-guide/UM10204.pdf): targets take no part in arbitration; 3 mA at 0.4 V
- [Texas Instruments: SLVA689A, I2C bus pullup resistor calculation](https://ti.com/lit/SLVA689): the pull-up formulas and rise times
- [Adafruit: TMP119 pinouts](https://learn.adafruit.com/adafruit-tmp119-high-precision-temperature-sensor/pinouts): 10 kΩ pull-ups; the alert pin is not on STEMMA QT
- [SparkFun: Qwiic](https://www.sparkfun.com/qwiic): 3.3 V only; pin order
- [Arduino: Wire reference](https://docs.arduino.cc/language-reference/en/functions/communication/wire/raw/): 32-byte buffer
- [Arduino: UNO Q](https://docs.arduino.cc/hardware/uno-q/): USB-C port, STM32U585, Qwiic connector
- [adafruit/circuitpython issue 9232](https://github.com/adafruit/circuitpython/issues/9232): I2CTarget does not set is_restarted on RP2040
- [CircuitPython: i2ctarget module](https://docs.circuitpython.org/en/latest/shared-bindings/i2ctarget/index.html): no arbitration or ARP support
- [CircuitPython](https://circuitpython.org/): a programming language for low-cost microcontroller boards, built on MicroPython and supported by Adafruit; code lives on the board’s disk drive (opened Dec 19, 2026)
- [Adafruit: The CIRCUITPY Drive](https://learn.adafruit.com/welcome-to-circuitpython/the-circuitpy-drive) (Welcome to CircuitPython!): a CircuitPython board shows up on a computer as a USB drive called CIRCUITPY, and code is edited on it directly (opened Dec 19, 2026)
- [CircuitPython documentation: Environment Variables](https://docs.circuitpython.org/en/latest/docs/environment.html): settings.toml at the root of CIRCUITPY, a UTF-8 file in a subset of TOML, read by user code and by CircuitPython at startup (opened Dec 19, 2026)
- [Arduino: Nicla Sense ME datasheet (ABX00050)](https://docs.arduino.cc/resources/datasheets/ABX00050-datasheet.pdf), §6.6 J5 ESLOV: a 5-pin JST-SH connector (SM05B-SRSS-TB), pin 1 5 V, 2 INT, 3 SCL, 4 SDA, 5 GND; no logic level stated (opened Dec 19, 2026)
- [Arduino blog: ESLOV (Sep 28, 2016)](https://blog.arduino.cc/2016/09/28/eslov-is-the-amazing-new-iot-invention-kit-from-arduino/): supplied by the author; the page redirected in a loop and could not be opened for this check
- [Nexperia (formerly NXP): AN10441, Level shifting techniques in I²C-bus design, Rev. 2 (Feb 10, 2020)](https://www.mouser.com/pdfDocs/AN10441.pdf): one N-channel MOSFET per bus line, gate to the lower supply, pull-ups on each side; Standard and Fast mode; isolates a powered-down side (opened Dec 19, 2026)
- [Adafruit: 4-channel I2C-safe bi-directional logic level converter, BSS138 (product 757)](https://www.adafruit.com/product/757): four BSS138 FETs with 10 kΩ pull-ups, following NXP’s application note (opened Dec 19, 2026)
- [Microsoft Accessibility Blog: working together to develop an HID standard for braille displays](https://blogs.microsoft.com/accessibility/working-together-to-develop-an-hid-standard-for-braille-displays/): Microsoft, Apple and others behind the USB-IF braille standard (opened Dec 19, 2026)
- [NVDA change #12523: support braille displays that conform to the HID Braille standard](https://app.semanticdiff.com/gh/nvaccess/nvda/commit/00cd67b737bc5b23a6f5e31cf28110b64ebf2fee): NVDA detects a display by usage page 0x41 (opened Dec 19, 2026)
- [hut crate: Usage Page 0x41 Braille Display](https://docs.rs/hut/latest/hut/enum.BrailleDisplay.html): generated from the HID Usage Tables; Screen Reader Control 0x06, Screen Reader Identifier 0x07 (opened Dec 19, 2026)
- [Freedom Scientific: the new USB HID braille standard](https://blog.freedomscientific.com/usbhid1): JAWS to support HID-compliant braille displays (opened Dec 19, 2026)
- [Microsoft Learn: KEYBOARD_EXTENDED_ATTRIBUTES structure](https://learn.microsoft.com/en-us/windows/win32/api/ntddkbd/ns-ntddkbd-keyboard_extended_attributes): HID usages for a keyboard’s form factor (0x2C1) and physical layout (0x2C3), and a language tag index (opened Dec 19, 2026)
- [Windows Experience Blog: post for the International Day of Persons with Disabilities (Dec 2026)](https://blogs.windows.com/windowsexperience/?p=180619): Narrator works with braille displays that use the HID standard, over USB or Bluetooth (opened Dec 19, 2026)
- [Google, The Keyword: TalkBack updates at Samsung Unpacked (Jan 2025)](https://blog.google/feed/samsung-unpacked-hearing-aid-talkback-updates/): braille displays over HID in TalkBack, first on the Galaxy S25, then on Android 15 devices (opened Dec 19, 2026)
- [Trace R&D Center: Macintosh SerialKeys readme (1995)](https://discmaster.textfiles.com/view/11956/ftp.trace.wisc.edu.zip/ftp.trace.wisc.edu/macskey/skeysv1.sit/readme): SerialKeys follows the GIDEI proposal, so that an AAC device can operate the computer through a serial port (opened Dec 19, 2026)
- [ISO/IEC 13066-1:2011, catalog entry](https://standards.iteh.ai/catalog/standards/iso/4ee5b352-8e61-4dee-b1e5-b9ce58dab73e/iso-iec-13066-1-2011): interoperability between information technology and assistive technology (from the repository’s related-standards notes; not opened again for this revision)
- [Makers Making Change: OpenAT Joysticks announcement (Neil Squire Society)](https://www.neilsquire.ca/openat-joysticks-to-increase-digital-access-for-canadians-with-disabilities/): open assistive joystick designs (from the repository’s related-standards notes; not opened again for this revision)
- [TSSFAA contact page](https://tssfaa.com/contact.html): where to send input on this proposal (opened Dec 19, 2026)
- [Microsoft: Community Promise](https://learn.microsoft.com/en-us/openspecs/dev_center/ms-devcentlp/8b8d1b7a-a10a-4667-9558-6d9c43adf60d): Microsoft’s promise covering implementations of the specifications it lists; HID Over I2C Protocol Specification 1.0 is on the list (a stored copy of Oct 15, 2026, read Dec 19, 2026)
- [Microsoft Learn: HID Over I2C Protocol Specification](https://learn.microsoft.com/en-us/previous-versions/windows/hardware/design/dn642101%28v=vs.85%29): the download page for version 1.0 (seen Dec 19, 2026; the specification itself was not opened)
- [Microsoft Learn: Plug and Play support for I2C](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/plug-and-play-support-and-power-management): the ACPI entries a HID over I2C device needs (the I2C bus, the GPIO interrupt and the HID descriptor address) and the enumeration sequence; supplied by the author (a stored copy of Sep 21, 2026, read Dec 19, 2026)
- [Voronova A: Human-Interfacing Devices: HID over I2C, Hackaday, Apr 17, 2024](https://hackaday.com/2024/04/17/human-interfacing-devices-hid-over-i2c/): HID over I2C in practice, with a microcontroller host that can poll when the interrupt is not used; supplied by the author (a stored copy of Nov 18, 2026, read Dec 19, 2026)
- [Microsoft Learn: Button capability arrays](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/button-capability-arrays): what Windows’ HID parser reports for each button usage or usage range that a report descriptor declares, with its string descriptors (read Dec 20, 2026)
- [Linux kernel: HID parser, drivers/hid/hid-core.c](https://github.com/torvalds/linux/blob/master/drivers/hid/hid-core.c): the local items it handles are Usage, Usage Minimum, Usage Maximum and Delimiter; the others, the string items among them, are ignored (master branch, read Dec 20, 2026)
- [Abilities Expo Los Angeles](https://www.abilities.com/los-angeles): the event page; Jan 14 to 16, 2027, at the Long Beach Convention Center; supplied by the author (a stored copy of Dec 19, 2026, read Dec 20, 2026)
- [RESNA: 2027 Developers’ Showcase](https://www.resna.org/Events/RESNA-2027-Conference/2027-Developers-Showcase): the call for submissions; standards or guidelines are eligible; deadline Feb 26, 2027; held Apr 30 to May 2, 2027, at Abilities Expo New York Metro in Edison, NJ (read Dec 20, 2026)
- [CAN in Automation: CAN XL](https://www.can-cia.org/can-knowledge/can-xl): data fields of 1 to 2,048 bytes; standardized in ISO 11898-1:2024; the controllers and transceivers it needs (read Dec 20, 2026)
- [Microsoft: Xbox Adaptive Controller](https://www.xbox.com/en-us/accessories/controllers/xbox-adaptive-controller): nineteen 3.5 mm ports
- [PlayStation: connecting external devices to the Access controller](https://www.playstation.com/en-us/support/hardware/access-expansion/): four 3.5 mm expansion ports
- [AbleGamers: HORI Flex](https://ablegamers.org/knowledge-base/hori-flex/): sixteen 3.5 mm ports plus two
- [AbleNet: connecting a switch](https://support.ablenetinc.com/?p=1781): 3.5 mm mono plug
- [Adafruit: Using the TRRS Trinkey as an assistive technology device](https://learn.adafruit.com/using-the-trrs-trinkey-as-an-assistive-technology-device?view=all): 3.5 mm mono switch plugs; splitters for two or three switches
- [Adafruit: DIY adaptive game controllers](https://learn.adafruit.com/diy-adaptive-game-controllers?view=all): on the Xbox Adaptive Controller’s 3.5 mm ports only tip and sleeve are used, a press connects tip to sleeve (normally open), and the pin is read at 1.8 V with an internal pull-up (John Park; published Jan 11, 2019, edited Aug 20, 2025; opened Dec 20, 2026)
- [Linux kernel: USB/IP protocol](https://docs.kernel.org/usb/usbip_protocol.html): USB devices exported over TCP/IP
- [IETF: RFC 6762, Multicast DNS](https://www.rfc-editor.org/rfc/rfc6762): local discovery
- [Raspberry Pi: HAT+ specification (PDF)](https://datasheets.raspberrypi.com/hat/hat-plus-specification.pdf): ID EEPROM on the ID pins

- [WHO and UNICEF: news release on the Global Report on Assistive Technology (May 16, 2022)](https://www.who.int/news/item/16-05-2022-almost-one-billion-children-and-adults-with-disabilities-and-older-persons-in-need-of-assistive-technology-denied-access--according-to-new-report): more than 2.5 billion people need assistive products, nearly one billion are denied access, about 3.5 billion by 2050 (the report itself not read)
- [Phillips B, Zhao H: Predictors of assistive technology abandonment, Assistive Technology 5(1):36-45, 1993](https://doi.org/10.1080/10400435.1993.10132205): 227 adults, 1,732 devices, 29.3% abandoned; four predictors, change in needs or priorities the strongest; communication aids too few to report on (read in full, Dec 18)
- [Strickland E, Harris M: Their Bionic Eyes Are Now Obsolete and Unsupported, IEEE Spectrum, Feb 15, 2022](https://spectrum.ieee.org/bionic-eye-obsolete): Argus II users after Second Sight stopped supporting the implant
- [Lewis PM, Rosenfeld JV: Electrical stimulation of the brain and the development of cortical visual prostheses: an historical perspective, Brain Research 1630:208-224, 2016](https://doi.org/10.1016/j.brainres.2015.08.038): Dobelle’s implants; reports Naumann’s memoir (2012) and Kotler’s Wired article (2002), neither read here
- [Deseret News: William Dobelle, 62, dies (Oct 16, 2004)](https://www.deseret.com/2004/10/16/19856099/william-dobelle-62-dies/): died Oct 5, 2004
- [Drew L: Abandoned: the human cost of neurotechnology failure, Nature, Dec 6, 2022](https://doi.org/10.1038/d41586-022-03810-5): ATI, Nuvectra and Freehand; pacemaker interchangeability; the 2021 connector survey (North et al., not read here)
- [Sherwood W: When Medical Device Companies Withdraw Support from Patients, PIRG, Oct 11, 2024](https://pirg.org/articles/when-medical-device-companies-withdraw-support-from-patients/): the exoskeleton repair refusal
- [Okun MS et al.: Definition of Implanted Neurological Device Abandonment: A Systematic Review and Consensus Statement, JAMA Network Open 7(4):e248654, 2024](https://doi.org/10.1001/jamanetworkopen.2024.8654): the consensus definition of device abandonment
- [Microsoft On the Issues: Technology sector collaborates to develop HID standard for braille displays (May 31, 2018)](https://blogs.microsoft.com/on-the-issues/2018/05/31/technology-sector-collaborates-to-develop-hid-standard-for-braille-displays/): the USB-IF HID standard for braille displays; plug and play without per-system drivers

## Revision history

Each revision of this document, oldest first: what changed and why. Add a row with every change.

| Date | What changed | Why |
|---|---|---|
| Dec 6, 2026 | Draft 1: survey of device-to-host, accessory-bus and formal standards, with a register sketch at 0x42 | First review of standards for the assistive device ecosystem |
| Dec 9, 2026 | Moved to Google Docs and opened for comments | Outside review |
| Dec 11, 2026 | Draft 2 and decision rounds 2 and 3; History section added; copied to the repository as docs/communication-standards-review.md | Author review of draft 1 |
| Dec 15, 2026 | Unreviewed label, superseded-in-part status note, the “Carried into the standard” and “Superseded by the Dec 15 HID standard” tables, the still-open note and the Dec 15 History entry (repository, draft-0.2 branch) | Author decided the HID standard (HID-BASIS.md) supersedes this review |
| Dec 17, 2026 | Google Doc and Claude Doc copies brought up to date with the repository’s draft-0.2 version of the review; this revision history added to every copy | Keep the shared copies current for commenters; the author asked for revisions to be tracked at the end of every document |
| Dec 17, 2026 | “Added from the braille display work (Dec 15 to 17)” table and a Dec 17 History entry; the matching changes in HID-BASIS.md, DESCRIPTOR.md and OIR-I2C.md (repository, draft-0.2 branch) | Author asked for the braille display chat’s insights to be merged into the standards document and effort |
| Dec 17, 2026 | “Added from the slider input work (Dec 16 to 17)” table and a Dec 17 History entry; the matching changes in HID-BASIS.md, MAPPING.md, DESCRIPTOR.md, OIR-I2C.md and docs/device-inventory.md (repository, draft-0.2 branch) | Author asked for the slider chat’s insights to be merged into the standards document and effort |
| Dec 17, 2026 | “Proposed from other projects (Dec 17 scan)” table and a Dec 17 History entry, from a scan of the saved notes of the other project chats; Claude Doc copy brought level with the Google Doc (slider section and this section) | Author asked for every chat to be scanned for insights and examples to integrate, and for the Claude Doc copy to be updated alongside the Google Doc |
| Dec 17, 2026 | “Proposed from other projects”: the chord and single-switch timing rows rewritten to keep them inside the device; the intro states the black-box rule and that the Dec 16 and later decisions win; the matching History entry adjusted | Author: Ordered Chords are handled inside the device, not exposed to the standard; each device black-boxes its input and output into an easily integrated, ideally existing, standard device with announced inputs and outputs; the Dec 16 updates supersede anything earlier |
| Dec 17, 2026 | Draft 3, restructured: new main body (Goal; The standard in the USB realm; Carrying it to other transports; Standard HID devices we look like; Discussion; Implementation by transport); the earlier sections moved unchanged into Appendices A to G, the Dec 11 review becoming Appendix F with its headings one level down; status note and byline updated | Author asked for the opening to state the goal of adopting existing standards, USB HID first, as both the mapping target and the standard to learn from; for history, examples and justification to move to appendices cited where relevant; and for a per-transport section that wraps the same core information on every interface |
| Dec 18, 2026 | Appendix H (Source check) added; corrections in the main body and Appendices E and F, each listed in Appendix H; a Dec 18 History entry; 37 sources added and three existing source notes updated | Author asked for every source and unconfirmed assumption to be checked, and for confirmed sources to be added, before the paper goes out for pre-press and review |
| Dec 18, 2026 | “Why this matters” section added ahead of Goal; nine sources added; a note on how they were read added to Appendix H; a Dec 18 History entry; status note and Sources intro updated | Author asked for a persuasive statement of why the standard matters, with the Sip-N-Puff example and verified, cited examples of abandoned assistive technology, including the vision implants |
| Dec 18, 2026 | Phillips and Zhao 1993 read in full: the “not read in full” marks removed from “Why this matters”, Sources and Appendix H; the sentence now gives 507 of 1,732 devices, names change in needs as the strongest predictor and says which devices the figure covers | Author supplied the paper; the abstract did not show that communication aids were too few to report on |
| Dec 18, 2026 | Sip-N-Puff USB behavior added to “Why this matters” and to the keyboard row of the standard-devices table; a “standard default, custom mapping as the fallback” point in the USB section; a “many identical devices” point in the Discussion; three rows in Appendix E; Appendix H note and History updated | Author described the Sip-N-Puff’s text-file HID keyboard and mouse configuration, proposed a standard default with custom mapping for hosts that do not follow the standard, and raised the case of many identical units on one host |
| Dec 18, 2026 | Appendix H: the 11073-20601 configuration ID row changed from unconfirmed to partly confirmed; Huang et al. 2020 added to Sources; a Dec 18 History entry | Author supplied an open-access paper that states the extended configuration range and the configuration caching rule |
| Dec 18, 2026 | “Relation to ISO/IEEE 11073-20601” section added after the Discussion: what is borrowed, what is kept aligned, what is not implemented, where 11073 is likely to matter, the purchased copy (details to be entered) and when a reader needs their own; a Dec 18 History entry | Author decided that ignoring the existing standard would undercut the argument for standards, and that the alignment should serve devices that may need 11073 conformance later, without making this standard depend on a paid document |
| Dec 19, 2026 | Relation to ISO/IEEE 11073-20601, Appendices A, E, F and H, Sources and History corrected against IEEE Std 11073-20601-2026: edition and purchase, standard-range allocation, configuration ID block 0x4000 to 0x40FF for our standard profiles, 0x0000 reserved, EUI-64 note, configuration change borrowed, byte-order note, aging independently; the Appendix H unconfirmed row on the ranges removed as settled; matching changes in HID-BASIS.md and DESCRIPTOR.md (repository, draft-0.2 branch) | Author bought the 2026 edition as the reference and asked for the review’s findings to be applied to every copy |
| Dec 19, 2026 | Review label renamed to “Unreviewed ADHD Brain Dump post AI assistant pass” here, in the Google Doc and in every labeled file of the repository (draft-0.2 branch) | Author: “ADHD slop” has an existing meaning that does not match the intent of the label |
| Dec 19, 2026 | “Why this matters”: the Tufty 2350 badge described as our demonstration of the assistive devices and of where standards help, in place of a heads-up display; the Appendix H note on unchecked statements updated | Author corrected the badge’s role |
| Dec 19, 2026 | Goal: the Sip-N-Puff as a multi-use device that is a HID keyboard or a HID mouse by its configuration file; two new points, expansion by configuration (the backward-compatibility rule, with separate devices where it does not fit) and configuration in human-readable text files; HID-BASIS.md §1 rules 9 and 10 added to match (repository, draft-0.2 branch) | Author set out how multi-use devices identify themselves and how devices are configured |
| Dec 19, 2026 | Goal, text-file configuration point: CircuitPython cited, with the CIRCUITPY USB drive and settings.toml; three sources added; matching links in HID-BASIS.md §1 rule 10 (repository, draft-0.2 branch) | Author asked for a reference to CircuitPython |
| Dec 19, 2026 | Goal, text-file configuration point: the CIRCUITPY drive and settings.toml detail moved from the sentence into a footnote; the sentence keeps the CircuitPython link | Author: too much detail in the configuration point |
| Dec 19, 2026 | I2C interrupt: a point in “Carrying it to other transports” (an interrupt pin on a 5-pin ESLOV connector beside the Qwiic port, not required for compliance); the I2C row of the transport table; a Discussion point on making the standard best first and bringing our own devices into line; the Appendix C row marked settled; two sources; matching changes in HID-BASIS.md §6 and open point 3, OIR-I2C.md and INTERFACES.md (repository, draft-0.2 branch) | Author: the interrupt saves the host from polling every device, while Qwiic-only hosts such as the badge keep working; our devices move to the two connectors in a later revision, after review (no boards changed yet) |
| Dec 19, 2026 | Speech units: proposed that they identify as a serial text device (USB CDC-ACM or UART, one spoken UTF-8 line at a time; T on I2C), named as speech units by ? and ?? and the display record; the I2C interrupt wording made a proposal with no boards changed until after review; matching changes in HID-BASIS.md §4 and §6 and INTERFACES.md §7 (repository, draft-0.2 branch) | Author proposed a serial text identity for speech units, which have no HID class; the author noted the standard is a proposal others may improve, so PCBs are not being updated yet |
| Dec 19, 2026 | I2C logic: a point in “Carrying it to other transports” proposing 3.3 V logic for compliant devices and 5 V tolerance where possible, with the AN10441 MOSFET level shifter in a footnote; two sources; matching changes in HID-BASIS.md §6 and open point 3 and OIR-I2C.md §3 (repository, draft-0.2 branch) | Author: modern electronics is 3.3 V and 5 V logic is not worth the cost, but a device must not be destroyed by a 5 V host |
| Dec 19, 2026 | Discussion: two points, speech units and screen readers (the HID Braille page 0x41 as a model for a possible speech page; to be understood before committing) and what this proposal is (a lot of work; we know protocols, not all of USB; corrections welcome); pointer from the speech-unit sentence; three sources; matching open point in HID-BASIS.md (repository, draft-0.2 branch) | Author: speech units have no HID class; look at screen readers before committing; put these thoughts in the Discussion |
| Dec 19, 2026 | Speech units: the sentence in “Carrying it to other transports” cut to “Speech units have no HID class.”; the serial text device proposal moved into the Discussion point on speech units and screen readers, with the braille-page usage IDs and a footnote of references; one source (Freedom Scientific) | Author: keep only the no-HID-class statement there and discuss the serial text device in the Discussion with the references found |
| Dec 19, 2026 | Discussion, “What this is”: the closing sentence opened up to “Input is welcome from everyone, especially USB, HID and protocol experts.” | Author: welcome input from all, not only corrections from specialists |
| Dec 19, 2026 | Byte order settled: little-endian locked for everything except messages for compliance with IEEE 11073-20601, which use MDER’s big-endian order; “under review” removed from the 11073 section and the Dec 19 History entry; the Byte order point and the decisions table row say so; matching change in HID-BASIS.md §5 (repository, draft-0.2 branch) | Author decided (option A): HID and our own records stay little-endian; 11073 compliance messages follow 11073 |
| Dec 19, 2026 | Footnotes on our own devices at their first mention (20: Sip-N-Puff, T-Rex Talker, Tufty badge code, Bunny Feeding Frenzy, Chordasaurus, UNO Q eye and head tracking, modular braille display, HIL tester, MSPM0 Seesaw, ElderCare speech co-processor, ESP32 speech add-on, T-Rex Talker Watch, Rubber Chicken Challenge, slider controller, autofire device, Categorically Obvious, MakeGood power chair, audio_as_input, Emotisaurus, Fruit Jam daughterboard), each with a short description; the eight with public repositories linked; a note above Sources that the others may become public later | Author: readers need to know what our devices are; link the public repositories and say the unlisted ones may become public later (not finished, licensing restrictions) |
| Dec 19, 2026 | The tester’s repository reference changed from Magic-HIL to Magic-Debugging-Device (Appendix D); matching change in docs/device-inventory.md (repository, draft-0.2 branch) | Author: the repository takes the device’s name, Magic Debugging Device |
| Dec 19, 2026 | Autofire device removed (the examples row, the Roles table and its footnote). The slider device is now the Slider Board, with its public repository (mkadie/SliderBoard) linked: working hardware, not yet reconfigured for special needs, useful for testing and learning as it is (Appendix D and its footnote); matching change in docs/device-inventory.md (repository, draft-0.2 branch) | Author: the autofire device has had only initial investigation, not a build; the throttle board was just pushed as the Slider Board |
| Dec 19, 2026 | Author’s review answers applied (draft 4): status note rewritten (this paper explains, the standards files are normative); label changed to Under review; Talker statements corrected; Freehand figure given as a range with a footnote; contact added and the patent remark removed; the 5-pin interrupt connector made optional but encouraged; new points on I2C discovery, scarce I2C addresses, 5 V power, USB where feasible, safety scope, unique ID privacy, locked-down systems, log files, standard profiles and keyboard layout; Related work section; screen-reader findings listed; names clarified (Talker Box, braille keypad, Talker MVP, T-Rex Talker Adaptive); Appendix B numbering, repository count, roles wording, footnote wording and US spelling fixed; Appendix H updated; seven sources; matching changes in the standards files (HID-BASIS.md, OIR-I2C.md, INTERFACES.md, I2C-ADDRESSES.md); full and lean copies of this paper added to the repository, which stays private until the author confirms the open IP check (repository issue 7) | Author’s answers to the pre-publication review of Dec 19 |
| Dec 19, 2026 | Appendix H: the two statements listed as not yet confirmed are now confirmed (the cap-mounted Sip-N-Puff unit needed new firmware for the badge; Chordasaurus has Ethernet) | Author’s confirmation of Dec 19 |
| Dec 19, 2026 | Discussion point “HID data on I2C and SPI” added, proposing Microsoft’s HID over I2C 1.0 in place of the OIR commands H, G and O; matching edits in “Carrying it to other transports” and the Implementation table; sources; matching changes in the standards files (HID-BASIS.md open point 26, OIR-I2C.md, INTERFACES.md) | Author’s review of the IP notes, Dec 19 |
| Dec 19, 2026 | Before public release, things that did not belong or were inapposite, put in after many continuous hours of work, were moved or removed. The Discussion point on HID data on I2C and SPI now rests on using existing standards and adds a pledge for SPI (an interface board from SPI to USB or I2C). Footnotes acknowledge other makers’ names (Qwiic, STEMMA QT, Qw/ST, ESLOV, Seesaw, Xbox Adaptive Controller); Acknowledgments section added (who did what, including the use of AI under the author’s direction); two sources on HID over I2C supplied by the author; matching changes in the repository (docs/ip-notes.md, HID-BASIS.md, INTERFACES.md, PATENTS.md, LICENSE.md, README.md) | Author’s decisions on the IP notes, Dec 19 |
| Dec 20, 2026 | History: the repository is public. It is a new repository that carries the commit history up to the release; the earlier private repository is kept as an archive. The repository states that no patent pledge is made in this draft | Public release |
| Dec 20, 2026 | Discussion: an exact key list in the HID report descriptor, proposed and open for discussion (HID-BASIS open point 27). Sources: Microsoft Learn on button capability arrays, and the Linux kernel HID parser | The author asked whether HID lets a keypad give its list of keys at the handshake |
| Dec 20, 2026 | The goal stated at the top and in the Goal section, with the victory layers. Key lists: a full-keyboard device uses the standard keyboard definition and a fixed-key device lists its keys (Goal, Discussion). Appendix I added: proposed default mappings, with a Discussion entry. History entry. Review label: changes of Dec 19 and 20 await review | The author’s direction: state the goal and who should be able to set a device up, say which devices are full keyboards and which list their keys, and propose default mappings for discussion |
| Dec 20, 2026 | Appendix I: numbered buttons present as number keys, starting with 1, with 0 as a possible tenth key; the Space and Enter note kept as a discussion point; a needs board that changes with its context, with a hold of 30 seconds or more to return to the needs board; where we will take the questions (Abilities Expo Los Angeles). Source added | The author’s answers to the points left open in Appendix I |
| Dec 20, 2026 | Appendix I: a discussion point on the hold time. 30 seconds was a starting number and is probably too long for an emergency; a shorter hold, or a key that always breaks out at once, may be better; the user should be able to configure it | The author’s direction, after a review note that 30 seconds is a long hold in an emergency |
| Dec 20, 2026 | The goal stated once, before “Why this matters”: the goal paragraph at the top combined with the goal statement and victory layers from the Goal section. New section “Introduction and background”: how the document started, where it stands (a proposal, planned for the RESNA 2027 Developers’ Showcase) and what has been demonstrated. A footnote for board names and a source added | The author’s direction |
| Dec 20, 2026 | “Our goal” made a section heading. The goal no longer says the first aim is a device that needs no configuration; it says we strive to make it so that no configuration is required for interoperability. The later “Goal” section retitled “Design criteria”, opening “We will attempt to comply with existing standards”. Cross-references updated | The author’s direction: the earlier wording contradicted “easy to configure and customize” |
| Dec 20, 2026 | Introduction and background: “We will extend it to our devices before the next Open Sauce” | The author found the earlier wording unclear |
| Dec 20, 2026 | Discussion: SPI and CAN framing, open for discussion (CAN XL, a start and stop scheme, or the data length with “message x of N”). Source added | The author’s ruling on HID-BASIS rule 4 in the review walk-through |
| Dec 20, 2026 | Discussion: “Group pizza toppings” (working name) added. A host and a device each list the mappings they accept, in order of preference, and settle on the highest-ranking one both have; the choice stays consistent, and the user can switch interfaces off on the device | The author’s proposal of Dec 20, for discussion; probably its own standard |
| Dec 20, 2026 | Discussion, “Group pizza toppings”: the author’s additions (each side can work with more than one standard; the pizza comparison). When the two lists rank differently the assistive input device’s order wins, so the example now selects gamepad. A note that the lists may need to be weighted. Wording fixes | The author’s edits and rulings of Dec 20: the assistive input device is the key interface point of the user experience |
| Dec 20, 2026 | Rulings from the author’s review of the figures written into the text: the system is purely 3.3 V, with 3.3 V on pin 1 of the 5-pin connector, which keeps the ESLOV pin order and must be keyed; button arrays are numbered across each row, top row first; the needs board’s hold is 5 seconds, and it has a first example design. Eight figures added, each with a caption and a reference in the text | The author’s review of the draft figures, Dec 20. The figures are informative and the text is normative, so the text had to say these things first |
| Dec 20, 2026 | Open Board Format defined in a footnote at its first mention (.obf, one board as JSON; .obz, a zip package), with a short gloss at two later mentions; Appendix H: the .obz package confirmed from the specification, its license still unconfirmed. MSPM0 removed from the current text: the byte-order rule, the orphan concept “MSPM0 on Seesaw” with its footnote, the Seesaw footnote, and the Fruit Jam daughterboard footnote (now a Seesaw I/O expander). A History entry records it | The author, Dec 20: define .obz if we reference it. We moved past the MSPM0, a compatibility layer we outgrew, so it is just Seesaw going forward; its mentions can go, with a record kept in the history |
| Dec 20, 2026 | The author’s review of the standards files and of this paper’s changes since Dec 19. Label changed to Reviewed. “The owner” is now “the author”. “Group pizza toppings”: weighted lists, with the assistive input device’s weights the greater by default. The ESLOV conflict stated; chaining encouraged. Appendix I: the user’s configuration wins. Appendix F: each of the 15 items of Dec 11 marked with where it stands; phrase shelf defined; two orphan concepts retired; the first deliverable marked done. Appendix H: two settled rows moved out of “Still unconfirmed”, the Seesaw address confirmed, the Open Board Format license row updated. A History entry | The author’s rulings of Dec 20 on the review packet |
| Dec 20, 2026 | Draft number raised to 5 in the byline, dated Dec 20. Normally-open, tip-to-sleeve switch wiring: cited to Adafruit’s guide to DIY adaptive game controllers under “Formal and de facto standards”; in Appendix H moved from “Still unconfirmed” to “Settled since”, with a note on the Dec 18 source check; the guide added to Sources. A History entry | The author, Dec 20: bump the draft number; agree with Adafruit |
| Dec 20, 2026 | The two links to RESNA’s 2027 Developers’ Showcase page (Introduction and Sources) now use the page’s 2027 address. The wording is unchanged | The links used an older address, with 2026 in its path, that serves the same 2027 page; RESNA’s own menu uses the 2027 address. The author approved the change |
| Dec 20, 2026 | Title changed from “Assistive device communication standards: review and recommendation” to “Assistive device communication standards for interoperability: review and recommendation” | The author, Dec 20: add “for interoperability” to the title |

[^1]: The Feather and the Fruit Jam are Adafruit boards, and the Raspberry Pi 400 is a Raspberry Pi computer built into a keyboard. We name them only to say what our devices were developed on.

[^2]: Freehand recipients: about 350 is the figure in Drew 2022 (Nature), and in the [transcript of a Vox Unexplainable podcast episode](https://docs.google.com/document/d/1QOlhhOTyEmfqWCo4BEHrYEjX2Ra9XWOT9bf4CUufFGA/export?format=pdf) on abandoned implants. About 250 is from [a social-media post by James Wu](https://friends.grishka.me/posts/631144), which we have not traced to a primary source.

[^3]: Xbox and the [Xbox Adaptive Controller](https://www.xbox.com/en-us/accessories/controllers/xbox-adaptive-controller) are Microsoft’s; PlayStation and the Access controller are Sony Interactive Entertainment’s. We name them only to say what a device works with.

[^4]: Sip-N-Puff: our breath and head input device, in CircuitPython. Sip and puff pressure give clicks and actions, and an IMU head mouse gives a pointer; a text configuration file sets whether it acts as a USB keyboard, a mouse, or a rotary encoder and buttons for the T-Rex Talker. Public repository: [mkadie/SipNPuff](https://github.com/mkadie/SipNPuff).

[^5]: T-Rex Talker: our AAC (speech-generating) device, in CircuitPython on the RP2350, developed on an Adafruit Fruit Jam with our own daughterboard. Inputs include buttons, a rotary encoder, touch, the Sip-N-Puff and eye tracking; it speaks 13 languages. Public repository of the MIT-licensed base code: [mkadie/T-Rex_Talker](https://github.com/mkadie/T-Rex_Talker).

[^6]: Pimoroni Tufty 2350: a programmable badge from Pimoroni (RP2350, color screen), not our product. Our code for it is the reference host for our I2C protocol and a demonstration platform. Public repository: [mkadie/Badgeware_Tufty](https://github.com/mkadie/Badgeware_Tufty).

[^7]: Bunny Feeding Frenzy: our free Python game, built as a test bed for the Sip-N-Puff, for Android, iOS, Windows, Linux and Mac. Public repository: [mkadie/bunnyfeedingfrenzy](https://github.com/mkadie/bunnyfeedingfrenzy).

[^8]: Chordasaurus: our chord keyboard that talks, on an Arduino UNO Q. It uses the six-key-plus-space braille (Perkins) layout by default, with word and phrase completion and speech. The hardware is open source and the firmware noncommercial. Public repository, published from a private development one: [mkadie/Chordasaurus](https://github.com/mkadie/Chordasaurus).

[^9]: A CircuitPython board shows up on a computer as a USB drive named CIRCUITPY ([Adafruit, The CIRCUITPY Drive](https://learn.adafruit.com/welcome-to-circuitpython/the-circuitpy-drive)) and reads its settings from settings.toml, a UTF-8 text file at the root of that drive ([CircuitPython documentation, Environment Variables](https://docs.circuitpython.org/en/latest/docs/environment.html)).

[^10]: Qwiic is SparkFun’s name for its I2C connector system on a 4-pin JST-SH connector ([SparkFun, Qwiic Connect System](https://www.sparkfun.com/qwiic)). Adafruit’s [STEMMA QT](https://learn.adafruit.com/introducing-adafruit-stemma-qt) and Pimoroni’s [Qw/ST](https://learn.pimoroni.com/article/what-is-qwst) use the same connector and pin order. The names belong to their makers; we use them to say what a device plugs into.

[^11]: ESLOV is Arduino’s name for its 5-pin connector system. The pin order is from Arduino’s announcement, linked in the text. ESLOV itself carries 5 V on pin 1, which this standard does not.

[^12]: The cheapest generally accepted way to make a 3.3 V I2C device 5 V tolerant is the bidirectional level shifter of application note AN10441 ([NXP, now Nexperia, Rev. 2, 2020](https://www.mouser.com/pdfDocs/AN10441.pdf)): one N-channel enhancement MOSFET per bus line, with its gate on the 3.3 V supply, its source on the device’s 3.3 V side and its drain on the host’s side, and pull-ups on each side to that side’s own supply. It works in Standard and Fast mode (to 400 kbit/s) and isolates a side that is powered down. A BSS138 is the usual part; [Adafruit’s 4-channel level shifter (product 757)](https://www.adafruit.com/product/757) is this circuit with four BSS138s and 10 kΩ pull-ups.

[^13]: Modular braille display: our refreshable braille display kit, built from 4-cell segment boards whose dots are driven by small coils, with routing keys, a rotary encoder and a joystick; designed as a text terminal under this standard. Repository not public yet.

[^14]: UNO Q eye and head tracking: our gaze and head tracking on an Arduino UNO Q. A camera follows the eyes or a head-worn tag, and a CircuitPython board presents the result to the host as a USB mouse. Public repository: [mkadie/Uno-Q-Eye-Tracking](https://github.com/mkadie/Uno-Q-Eye-Tracking).

[^15]: The Braille Display page and an example descriptor: [Apple’s Braille HID reference](https://developer.apple.com/documentation/accessibility/braille-hid-reference-for-connecting-to-apple-platforms). Who developed it: [Microsoft Accessibility Blog](https://blogs.microsoft.com/accessibility/working-together-to-develop-an-hid-standard-for-braille-displays/). Screen-reader support: [NVDA change #12523](https://app.semanticdiff.com/gh/nvaccess/nvda/commit/00cd67b737bc5b23a6f5e31cf28110b64ebf2fee) finds a display by its top-level usage page 0x41, and [Freedom Scientific](https://blog.freedomscientific.com/usbhid1) committed JAWS to HID braille displays. The usage IDs: the [hut crate](https://docs.rs/hut/latest/hut/enum.BrailleDisplay.html), generated from the HID Usage Tables.

[^16]: HIL tester: our Magic Debugging Device (MDD), a hardware-in-the-loop test ecosystem: an RP2350B base tester with plug-on test boards, run from a PC or a Ventuno Q. Here it is the conformance tester. Repository not public yet.

[^17]: Open Board Format (OBF) is an open file format for AAC communication boards ([openboardformat.org](https://www.openboardformat.org/)). A .obf file is a JSON text file that describes one board: its buttons, its images and sounds, and the grid that lays the buttons out. A .obz file is a zip archive of one or more .obf files, with any images and sounds stored beside them; when it holds more than one board, a manifest.json at its root names the root board and gives the path of each board, image and sound; the format’s site lists it as openly licensed ([the format’s specification](https://docs.google.com/document/d/1Bnl5neOf9-y53yOAGjd8BzQ7jvAdLhcB6y9Zw7ITYbA/export?format=pdf), read Dec 20, 2026).

[^18]: Slider Board: four slide potentiometers, a rotary encoder and a screen in a 3D-printed case, on an Adafruit Feather. It was built (as ThrottleBoard) to simulate the CAN bus of Jay Leno’s 1914 Detroit Electric for testing its dash ECU, and has also served as a simple CAN simulator and a Windows volume control. It is working hardware, not yet reconfigured for special needs (USB or I2C assistive input is planned), but useful for testing and learning as it is. Public repository: [mkadie/SliderBoard](https://github.com/mkadie/SliderBoard).

[^19]: Rubber Chicken Challenge: our booth game in which players squeeze a rubber chicken, read by the same air-pressure sensor as the Sip-N-Puff, to steer through a T-Rex Talker menu. Part of the Sip-N-Puff project; no repository of its own.

[^20]: Categorically Obvious: our web game that learns where people expect words and phrases to sit in AAC menus, to build better menu systems; in a test alpha, for adults only until a children’s privacy (COPPA) review is done. Repository not public yet.

[^21]: audio_as_input: our sound input device, split off from the T-Rex Talker, with its own processor: simple sounds, volume and tone as input, not speech-to-text. Depending on its mode it identifies as a keyboard or as a stream of sound measurements. Repository not public yet.

[^22]: T-Rex Talker Watch: a wrist-worn T-Rex Talker for people who cannot speak in some situations, such as selective mutism. It must look like an ordinary watch, and it sends phrase IDs to a phone app over Bluetooth LE. Repository not public yet.

[^23]: ElderCare speech co-processor: a speech processor planned for our elder-care version of the T-Rex Talker; design notes only so far. Repository not public yet.

[^24]: ESP32-S3/P4 Piper speech add-on (Esp32_p4_TTS): our speech unit; text comes in over a UART and the Piper speech engine speaks it. Repository not public yet.

[^25]: Emotisaurus: our entry in Hackster’s Emotion in Motion contest, a body-language robot on an Arduino UNO R4 WiFi that adds emotion to AAC messages. Repository not public yet.

[^26]: Fruit Jam daughterboard: the Adafruit Fruit Jam (RP2350B) is our development base; our daughterboard adds a Seesaw I/O expander, battery charging and the T-Rex Talker connectors. Repository not public yet.

[^27]: Talker MVP: our T-Rex Talker for involuntary and selective mutism.

[^28]: T-Rex Talker Adaptive: a planned branch of the T-Rex Talker with more computing power, which uses AI to learn with its user and adapt to their needs.

[^29]: MakeGood power chair: a powered wheelchair platform we are developing with MakeGood, with proportional joystick input and CAN to the motor controllers. Public repository: [mkadie/MakeGoodPowerChair](https://github.com/mkadie/MakeGoodPowerChair).

[^30]: Seesaw is Adafruit’s I2C helper firmware and protocol ([Adafruit, seesaw guide](https://learn.adafruit.com/adafruit-seesaw-atsamd09-breakout)).
