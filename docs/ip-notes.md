> **Reviewed by the author on 2026-12-20** (first reviewed 2026-12-19;
> [Revision history](#revision-history)). A review may or may not have been sufficient.

# IP notes — licences, copyright, trademarks, and the law we cannot see

What the standards may use, and how. The gamepad mapping that started these notes now
lives in [../standards/MAPPING.md](../standards/MAPPING.md) §5 (positional names, every
system including the restricted ones). This file keeps the IP reasoning behind it.

> **Not legal advice.** This is a maker's survey of public sources. Facts marked
> *(may require further review)* still need their primary source checked. See also the note on external and
> international law in [../PATENTS.md](../PATENTS.md).
>
> **Scope.** These standards use existing standards wherever possible. Some material
> that did not belong here was moved or removed before public release (see the README).

## 1. Policy for this repository

* **Mappings of every system are listed**, including closed or restricted ones (console
  labels, XInput). A mapping is a list of facts that people need. Listing it is not
  implementing the protocol.
* **Tables are written in our own words**, with sources cited. Nothing is copied from
  vendor documents: no prose, diagrams, artwork or logos.
* **Brand names appear only as plain words** in compatibility columns. The standards' own
  names are positional or functional (south, SELECT).
* **Closed protocols are not re-implemented** by these standards (INTERFACES.md §8).

## 2. USB HID as the baseline — is it open enough?

* **The numbers are free to use; the documents are not free to copy.** The HID
  specification and the HID Usage Tables (current version 1.7, with a JSON file of every
  usage) can be downloaded from usb.org. They are copyright of the USB-IF. Older versions
  allow reproduction "for internal use only". So the standards **cite usage numbers and
  link the USB-IF documents**, as every operating system's source does (for example
  FreeBSD's `usb_hid_usages` list).
* **Licences.** The USB-IF's licences come through the **USB Adopters Agreement**, for
  companies that sign it. Makers usually build on chips and USB stacks from vendors who
  have signed.
* **Logos and certification** ("USB", "Certified USB") are trademarks and need the
  USB-IF's programme. These standards make no logo claims.
* **Verdict.** USB HID is not proprietary in any way that stops its use as the common
  language for mapping. It is the most widely implemented input standard there is.

### Other existing standards and parts we use *(added 2026-12-19)*

* **HID over I2C.** Microsoft's specification, version 1.0. Microsoft has made it free to
  implement under its [Community Promise](https://learn.microsoft.com/en-us/openspecs/dev_center/ms-devcentlp/8b8d1b7a-a10a-4667-9558-6d9c43adf60d). It is proposed as the way to carry HID
  descriptors and reports on I2C (HID-BASIS.md §8, open point 26).
* **HID over SPI — our pledge.** If an intellectual-property problem turns up with HID
  over SPI, we will solve it with an interface board that takes SPI to USB or I2C.
* **I2C.** These standards do not implement I2C. Devices use microcontrollers and ICs
  that implement it.
* **IEEE 11073-20601 and SAE J1939.** We take ideas and cite numbers (the configuration
  pattern; a unique ID with an address that can change). No text is copied from either.
* **Open Board Format.** Talker phrase sets export in it. Its site,
  [openboardformat.org](https://www.openboardformat.org/), lists the format as openly
  licensed *(the author, Dec 20)*. The licence's name and terms are not recorded here yet
  *(may require further review)*.
* **Connector and product names** (Qwiic, STEMMA QT, Qw/ST, ESLOV, Seesaw and others)
  belong to their makers and are acknowledged in the
  [README](../README.md#names-and-acknowledgments).

## 3. What the sources say about IP

### Copyright — tables of facts, written in our own words

* Copyright protects *expression*, not a "system" or "method of operation" (US 17 U.S.C.
  §102(b)). A list saying "south button = index 0" is close to a bare fact, or a method
  of operation.
* In **Google v. Oracle** (US Supreme Court, 2021), re-implementing a software interface
  for compatibility was held to be fair use. The Court did not decide whether interfaces
  can be copyrighted at all.
* **Practice for this repository:** write every table ourselves, cite the source, and
  never copy diagrams, artwork, prose or logos from vendor documents.

### Trademarks — "compatible with X" in plain text is generally allowed

* **Nominative fair use** lets you name another company's product to say what yours
  works with ("compatible with the Xbox Adaptive Controller"), provided:
  * the name is needed to identify it;
  * only the name is used (no logo, no styling);
  * nothing suggests endorsement.

  Courts are not uniform, so check the wording before a product ships.
* **Practice:**
  * Brand names (Xbox, PlayStation, Nintendo) appear only in informative compatibility
    tables, as plain words.
  * The standard's own names are positional.
  * No console logos or button symbols as artwork.
  * No brand in the name of a standard or a device.

### Closed protocols and other bodies' policies

* **Closed, licensed protocols are out of scope.**
  * Xbox consoles have required Microsoft-licensed authentication chips in wired and
    wireless controllers. Since late 2023 they have blocked unlicensed USB accessories
    (press reports; error 0x82d60002).
  * PlayStation is reported to do similar *(may require further review)*.

  The standard therefore reaches consoles **only through the XAC's open 3.5 mm jacks**
  (made for third-party switches) or through licensed products. It never by
  re-implementing a console's controller protocol.
* **W3C Gamepad.** W3C's patent policy will not approve a *Recommendation* unless the
  essential claims are available royalty-free from the working group's participants. The
  Gamepad specification is still a draft (a Working Draft of 2026-11-19, checked
  2026-12-19). Citing its button order is low-risk either way.
* **XAC and similar hubs (a note, not part of the standards).** A device that is meant to
  plug into an Xbox Adaptive Controller or a similar hub should have that connection
  reviewed separately.

### USB identifiers

* A USB device needs a vendor ID and product ID. A vendor ID from the USB-IF costs money.
  Open-source projects can get a free product ID under vendor ID **0x1209** from
  **pid.codes**, which requires an open licence for the project.
* Borrowing another company's IDs (for example a dev board's default CircuitPython IDs)
  is fine for prototypes, but not for released devices.

## 4. Our own licence

* **Decided:** the text is **CC BY-SA 4.0** (share-alike, [LICENSE.md](../LICENSE.md)).
* **Patents:** CC BY-SA 4.0 does not license patents (§2(b)(2)), and **no patent pledge is
  made in this draft** (changed 2026-12-19). The author intends to add a royalty-free
  pledge when this work is set up as a business, for new patents that grants or similar
  terms may require him to obtain ([PATENTS.md](../PATENTS.md)).
* **Decided:** code is **MPL-2.0**. The author chose embeddable share-alike, and MPL-2.0 was
  picked over LGPL-3.0 for these reasons:
  * it is copyleft per file, with no re-linking duty, which LGPL places on statically
    linked microcontroller firmware;
  * it has an explicit contributor patent grant;
  * it is GPL-compatible.

  Creative Commons advises against CC licences for software.
* **Implementing is not adapting.** Building a device, host or program that follows the
  standards does not make it an adaptation of the text. The numbers the standards define
  are free to use in any product (LICENSE.md).
* **Author and AI use.** The author directs this work: the goals, the technical decisions
  and the review are his. An AI system (Claude, Anthropic) drafts and edits text under
  his direction. The US Copyright Office's report of January 2025 says that using AI to
  assist does not bar copyright, and that protection needs a human to have determined
  the expressive elements.

## Sources

* Linux kernel, [Gamepad Specification](https://docs.kernel.org/6.12/input/gamepad.html).
* [W3C Gamepad, Working Draft of 19 November 2026](https://www.w3.org/TR/2026/WD-gamepad-20261119/); [W3C Patent Policy](https://www.w3.org/policies/patent-policy/).
* [SDL_GameControllerDB](https://www.github.com/mdqinc/SDL_GameControllerDB).
* Copyright: [EFF, Oracle v. Google](https://www.eff.org/cases/oracle-v-google); [CACM, "Reimplementing software interfaces is fair use"](https://cacm.acm.org/opinion/reimplementing-software-interfaces-is-fair-use).
* Trademark: [Nominative use (Wikipedia)](https://en.wikipedia.org/wiki/Nominative_use); [Ninth Circuit model jury instruction 15.26](https://www.ce9.uscourts.gov/jury-instructions/civil/chapter-15/15-26-defenses-nominative-fair-use/); [Fish & Richardson, third-party trademarks](https://www.fr.com/third-party-trademarks-fair-use-or-foul/).
* HID over I2C: [Microsoft Community Promise, with its list of covered specifications](https://learn.microsoft.com/en-us/openspecs/dev_center/ms-devcentlp/8b8d1b7a-a10a-4667-9558-6d9c43adf60d); [Microsoft Learn, Plug and Play support for I2C](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/plug-and-play-support-and-power-management); [Voronova, Human-Interfacing Devices: HID over I2C (Hackaday, 2024)](https://hackaday.com/2024/04/17/human-interfacing-devices-hid-over-i2c/).
* AI and copyright: [US Copyright Office, Part 2 of its report on artificial intelligence (Jan 29, 2025)](https://www.copyright.gov/newsnet/2025/1060.html).
* Console authentication: [Windows Central](https://www.windowscentral.com/gaming/xbox/as-microsoft-blocks-xbox-fighting-game-and-disability-accessories-xim-cheaters-will-escape-the-ban); [GamesRadar](https://www.gamesradar.com/xbox-is-cracking-down-on-third-party-gamepads-heres-how-controllers-actually-get-their-official-licensing); [Techdirt](https://www.techdirt.com/2023/11/01/microsoft-suddenly-decides-to-prevent-third-party-accessories-from-working-on-xbox/).
* USB IDs: [Hackaday, "USB PIDs for all"](https://hackaday.com/2015/04/03/usb-pids-for-all); [pid.codes FAQ](https://github.com/digitarhythm/pidcodes.github.com/blob/master/faq.md).
* XAC: [Adafruit, DIY adaptive game controllers](https://learn.adafruit.com/diy-adaptive-game-controllers?view=all).

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-20 | Reviewed by the author. The W3C Gamepad link now goes to the Working Draft that was checked (19 November 2026). Open Board Format added to the existing standards we use. Two unchecked items tagged | The author's rulings in the review |
| 2026-12-20 | Public release: material that did not belong here was moved or removed | The author's decision before public release |
| 2026-12-19 | Reviewed by the author. HID over I2C under Microsoft's Community Promise; the HID over SPI pledge; no patent pledge in this draft; the note on the author and AI use | The author's review of the IP notes |

A review may or may not have been sufficient. Parts that may require further review are
marked where they stand.
