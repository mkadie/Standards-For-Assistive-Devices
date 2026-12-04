# Gamepads and game controllers — the mapping, and what is (and isn't) free to use

Two goals:

1. Bring gamepads and game controllers into the standard, so that every OIR action has a
   fixed gamepad equivalent.
2. Find out whether any of those mappings sit behind a **patent**, **copyright** or
   **trademark**. Does a standard that lists "compatible with X" count as using X?

> **Not legal advice.** This is a maker's survey of public sources, written to find the
> right questions. The questions in §4 should go to an IP lawyer before the repositories
> go public. Facts marked *(verify)* still need their primary source checked.

## 1. Name buttons by position, not by letter

Game controllers disagree about letters. On an Xbox pad, **A** is the bottom face button.
On a Nintendo pad, **A** is the right one. The Linux kernel solved this by naming the four
face buttons by **position**: `BTN_SOUTH`, `BTN_EAST`, `BTN_WEST`, `BTN_NORTH`. Its
Gamepad Specification says the buttons "are differently labeled on most devices". SDL3
does the same (`SDL_GAMEPAD_BUTTON_SOUTH`, and so on).

**OIR adopts positional names.** The standard says "south button", never "A". Brand
letters appear only in the informative compatibility table (§2), and only in plain text.

Confirm / cancel convention:

* **Default.** SELECT = **south** and BACK = **east**. This is the W3C "primary button
  first" order, and Xbox, Android and current PlayStation follow it.
* **Regional difference.** Some regions and older consoles confirm with **east**
  *(verify which)*. A host MAY swap the two. A device never swaps them, because it
  reports meaning (SELECT), not a button.

## 2. The mapping: OIR action → gamepad

| OIR action | position | Linux evdev | W3C standard gamepad index *(verify)* | Android `KeyEvent` | SDL3 gamepad button | USB HID | XAC jack |
|---|---|---|---|---|---|---|---|
| UP | d-pad up | `BTN_DPAD_UP` 0x220 | 12 | `KEYCODE_DPAD_UP` 19 | `DPAD_UP` | hat switch, or Button page | D-pad up |
| DOWN | d-pad down | `BTN_DPAD_DOWN` 0x221 | 13 | `KEYCODE_DPAD_DOWN` 20 | `DPAD_DOWN` | hat switch, or Button page | D-pad down |
| LEFT | d-pad left | `BTN_DPAD_LEFT` 0x222 | 14 | `KEYCODE_DPAD_LEFT` 21 | `DPAD_LEFT` | hat switch, or Button page | D-pad left |
| RIGHT | d-pad right | `BTN_DPAD_RIGHT` 0x223 | 15 | `KEYCODE_DPAD_RIGHT` 22 | `DPAD_RIGHT` | hat switch, or Button page | D-pad right |
| SELECT | face **south** | `BTN_SOUTH` 0x130 | 0 | `KEYCODE_BUTTON_A` 96 | `SOUTH` | Button 1 | the south face button (labelled A on Xbox) |
| BACK | face **east** | `BTN_EAST` 0x131 | 1 | `KEYCODE_BUTTON_B` 97 | `EAST` | Button 2 | the east face button (B on Xbox) |
| AUX | face **west** | `BTN_WEST` 0x134 | 2 | `KEYCODE_BUTTON_X` 99 | `WEST` | Button 3 | the west face button (X on Xbox) |
| HOME | centre / guide | `BTN_MODE` 0x13c | 16 | `KEYCODE_BUTTON_MODE` 110 | `GUIDE` | Button 13 *(verify; varies)* | none (the guide button is on the controller itself) |
| *(spare)* | face **north** | `BTN_NORTH` 0x133 | 3 | `KEYCODE_BUTTON_Y` 100 | `NORTH` | Button 4 | the north face button (Y on Xbox) |

* **Pointer (OIR Level 2).** X/Y maps to the left stick: Linux `ABS_X` / `ABS_Y`, W3C
  axes 0 / 1, the HID Generic Desktop X / Y. The sign convention is the same everywhere:
  +X right, +Y down.
* **More gamepad buttons.** Shoulders, triggers, start and view/select are **not**
  standard actions. A device MAY offer them as an optional extension block later, under
  the same positional names (`BTN_TL`, `BTN_TR`, `BTN_START`, `BTN_SELECT`).
* **The SDL GameControllerDB** is a community database of mappings for hundreds of real
  controllers, under the **zlib** licence *(verify upstream)*. It is how a host can read
  an arbitrary USB gamepad as OIR actions. We reference it; we do not copy it. If entries
  are ever copied, the zlib notice must go with them.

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

## 4. Our own licence, and the patent gap

* **Decided:** the standards text is **CC BY-SA 4.0** (share-alike). Anyone may use,
  adapt and expand it, and adaptations stay under the same licence.
* **The gap:** CC BY-SA 4.0 **does not license patents** (§2(b)(2): "Patent and
  trademark rights are not licensed under this Public License"). So the licence alone
  does not stop a contributor from patenting part of the standard and charging for it.
  Standards bodies close this gap with a royalty-free patent commitment from
  contributors, as the W3C patent policy and the Open Web Foundation Agreement do.
* **Proposal:** add a short **royalty-free patent pledge** that every contributor
  accepts: no patent claims asserted against anyone implementing the standard. *(Owner
  decision.)*
* **Code** (reference drivers, the conformance tester): Creative Commons advises against
  CC licences for software. Share-alike options for code:
  * **GPL-3.0**: strong share-alike.
  * **LGPL-3.0 / MPL-2.0**: improvements to our files stay open, but makers can still
    embed them in their own firmware. Better for adoption.

  *(Owner decision.)*

## 5. Questions for an IP lawyer (before going public)

1. Does publishing an interoperability standard that lists brand-name compatibility (an
   XAC jack table, Xbox-style letters in an informative table) carry any trademark or
   contributory-infringement risk? Is our "positional names in the standard, brands only
   in plain-text compatibility tables" rule enough?
2. Do US 11,219,821 B2 or related patents cover *devices that plug into* the XAC's 3.5 mm
   jacks, or only the host side? Are there other patents we should search (switch
   interfaces, sip-and-puff, head pointers)?
3. Does CC BY-SA 4.0 plus a contributor patent pledge give implementers enough
   protection? Should we use a ready-made specification licence (Open Web Foundation
   Agreement) for the patent part instead?
4. Is reading arbitrary gamepads through the SDL GameControllerDB, and listing its
   mappings, compatible with our share-alike licence (zlib → CC BY-SA)?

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
