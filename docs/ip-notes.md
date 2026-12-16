> **Unreviewed ADHD slop / Brain Dump post AI assistant pass**

# IP notes — patents, copyright, trademarks, and the law we cannot see

What the standards may use, and how. The gamepad mapping that started these notes now
lives in [../standards/MAPPING.md](../standards/MAPPING.md) §5 (positional names, every
system including the restricted ones). This file keeps the IP reasoning behind it.

> **Not legal advice.** This is a maker's survey of public sources, written to find the
> right questions. The questions in §5 should go to an IP lawyer before the repositories
> go public. Facts marked *(verify)* still need their primary source checked. See also
> the note on external and international law in [../PATENTS.md](../PATENTS.md).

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
* **Patents.** The USB-IF's patent licences come through the **USB Adopters Agreement**: a
  reciprocal, royalty-free licence for compliant products, for companies that sign it.
  Makers usually build on chips and USB stacks from vendors who have signed. Whether a
  small open-hardware maker needs to sign anything is a lawyer question (§5).
* **Logos and certification** ("USB", "Certified USB") are trademarks and need the
  USB-IF's programme. These standards make no logo claims.
* **Verdict.** USB HID is not proprietary in any way that stops its use as the common
  language for mapping. It is the most widely implemented input standard there is.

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

### Patents — documents versus devices

* A patent is infringed by **making, using, selling or importing** something that does
  what a claim describes. Publishing a document that *describes* a mapping is generally
  not that. But a device or host built from the document could be, if what it does
  falls under someone's claims. *(Whether a published standard could count as "inducing"
  infringement is a question for the lawyer.)*
* A button-to-index table is unlikely to be patentable subject matter on its own.
  *Hardware and methods around it can be.* One example found: Microsoft **US 11,219,821
  B2**, "Analog voltage based computing device input system". Its text describes inputs
  on **3.5 mm connectors**. It is probably related to the XAC; that is not confirmed, and
  the claims have not been read.
  * Our devices only **close a switch into** an XAC jack, using Microsoft's product as
    designed.
  * A **host** that reads analog voltages on 3.5 mm jacks the way the XAC does would need
    a patent check first.
* **Closed, licensed protocols are out of scope.**
  * Xbox consoles have required Microsoft-licensed authentication chips in wired and
    wireless controllers. Since late 2023 they have blocked unlicensed USB accessories
    (press reports; error 0x82d60002).
  * PlayStation is reported to do similar *(verify)*.

  The standard therefore reaches consoles **only through the XAC's open 3.5 mm jacks**
  (made for third-party switches) or through licensed products. It never by
  re-implementing a console's controller protocol.
* **W3C Gamepad.** W3C's patent policy will not approve a *Recommendation* unless the
  essential claims are available royalty-free from the working group's participants. The
  Gamepad specification is still a draft *(verify its current status)*. Citing its button
  order is low-risk either way.

### USB identifiers

* A USB device needs a vendor ID and product ID. A vendor ID from the USB-IF costs money.
  Open-source projects can get a free product ID under vendor ID **0x1209** from
  **pid.codes**, which requires an open licence for the project.
* Borrowing another company's IDs (for example a dev board's default CircuitPython IDs)
  is fine for prototypes, but not for released devices.

## 4. Our own licence and the patent pledge

* **Decided:** the text is **CC BY-SA 4.0** (share-alike, [LICENSE.md](../LICENSE.md)).
* **Decided:** every contributor gives a **royalty-free patent pledge**
  ([PATENTS.md](../PATENTS.md)). CC BY-SA 4.0 does not license patents (§2(b)(2)), so this
  closes the gap. The pledge is modelled on the royalty-free commitments of standards
  bodies (the W3C patent policy, the Open Web Foundation Agreement), with defensive
  termination. It carries a note that laws elsewhere, and rights we cannot see, may limit
  it.
* **Decided:** code is **MPL-2.0**. The owner chose embeddable share-alike, and MPL-2.0 was
  picked over LGPL-3.0 for these reasons:
  * it is copyleft per file, with no re-linking duty, which LGPL places on statically
    linked microcontroller firmware;
  * it has an explicit contributor patent grant;
  * it is GPL-compatible.

  Creative Commons advises against CC licences for software.

## 5. Questions for an IP lawyer (before going public)

1. Does publishing an interoperability standard that lists brand-name compatibility (an
   XAC jack table, Xbox-style letters in an informative table) carry any trademark or
   contributory-infringement risk? Is our "positional names in the standard, brands only
   in plain-text compatibility tables" rule enough?
2. Do US 11,219,821 B2 or related patents cover *devices that plug into* the XAC's 3.5 mm
   jacks, or only the host side? Are there other patents we should search (switch
   interfaces, sip-and-puff, head pointers)?
3. Does CC BY-SA 4.0 plus our own patent pledge (PATENTS.md) give implementers enough
   protection? Should the pledge be replaced by a ready-made specification licence (the
   Open Web Foundation Agreement)?
4. Is reading arbitrary gamepads through the SDL GameControllerDB, and listing its
   mappings, compatible with our share-alike licence (zlib → CC BY-SA)?
5. Does an open-hardware maker who ships a USB HID device need the USB Adopters Agreement
   for patent cover, or is a vendor's chip and stack enough?
6. Bluetooth: what does a small maker need (SIG membership, qualification) before
   selling a Bluetooth HID device?
## Sources

* Linux kernel, [Gamepad Specification](https://docs.kernel.org/6.12/input/gamepad.html).
* [W3C Gamepad (working draft)](https://www.w3.org/TR/2021/WD-gamepad-20210408/); [W3C Patent Policy](https://www.w3.org/policies/patent-policy/).
* [SDL_GameControllerDB](https://www.github.com/mdqinc/SDL_GameControllerDB).
* Copyright: [EFF, Oracle v. Google](https://www.eff.org/cases/oracle-v-google); [CACM, "Reimplementing software interfaces is fair use"](https://cacm.acm.org/opinion/reimplementing-software-interfaces-is-fair-use).
* Trademark: [Nominative use (Wikipedia)](https://en.wikipedia.org/wiki/Nominative_use); [Ninth Circuit model jury instruction 15.26](https://www.ce9.uscourts.gov/jury-instructions/civil/chapter-15/15-26-defenses-nominative-fair-use/); [Fish & Richardson, third-party trademarks](https://www.fr.com/third-party-trademarks-fair-use-or-foul/).
* Patent: [US11219821B2 (Google Patents)](https://patents.google.com/patent/US11219821).
* Console authentication: [Windows Central](https://www.windowscentral.com/gaming/xbox/as-microsoft-blocks-xbox-fighting-game-and-disability-accessories-xim-cheaters-will-escape-the-ban); [GamesRadar](https://www.gamesradar.com/xbox-is-cracking-down-on-third-party-gamepads-heres-how-controllers-actually-get-their-official-licensing); [Techdirt](https://www.techdirt.com/2023/11/01/microsoft-suddenly-decides-to-prevent-third-party-accessories-from-working-on-xbox/).
* USB IDs: [Hackaday, "USB PIDs for all"](https://hackaday.com/2015/04/03/usb-pids-for-all); [pid.codes FAQ](https://github.com/digitarhythm/pidcodes.github.com/blob/master/faq.md).
* XAC: [Adafruit, DIY adaptive game controllers](https://learn.adafruit.com/diy-adaptive-game-controllers?view=all).
