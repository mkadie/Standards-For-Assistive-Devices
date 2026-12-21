# Licence

The standards and documentation in this repository are licensed under the
**Creative Commons Attribution-ShareAlike 4.0 International** licence (CC BY-SA 4.0).

<https://creativecommons.org/licenses/by-sa/4.0/>
(full legal code: <https://creativecommons.org/licenses/by-sa/4.0/legalcode>)

You may share, adapt and expand these standards for any purpose, including commercially,
as long as you **give credit** ("Assistive Device Communication Standards for Interoperability", with a link to this
repository) and **share your adaptations under the same licence**. We want these standards
adopted and extended.

**Implementing is not adapting.** Building a device, host or program that follows these
standards does not make it an adaptation of this text. The numbers the standards define
(usages, record and command numbers, addresses, report layouts) are free to use in any
product, under any licence.

**Author.** The standards are written by Michael "T-Rex" Kadie, TSSFAA (T-Rex Successful,
Slightly Famous, Autistic Adult). He directs the work: the goals, the technical decisions
and the review are his. The text is drafted and edited with an AI system (Claude,
Anthropic) under his direction.

**Patents:** CC BY-SA 4.0 does not license patents, and no patent pledge is made in this
draft. See [PATENTS.md](PATENTS.md), which also notes the limits of what we can know
about other countries' laws.

## Code

**Code** in this repository is licensed under the **Mozilla Public License 2.0** (MPL-2.0).
This covers reference drivers, device libraries, the conformance tester and code examples
taken from the standards.

<https://mozilla.org/MPL/2.0/>

MPL-2.0 is share-alike **per file**:

* changes to our files must stay open under MPL-2.0;
* the files can be built into any firmware or product, open or closed, without changing
  the licence of the maker's own files.

That suits microcontroller firmware, which is linked into one image. MPL-2.0 also carries
its own patent grant from contributors, for the code they contribute. It is compatible
with the GPL.

Each code file starts with this notice:

```
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
```

Short code snippets inside the standards text (for example the host example in OIR-I2C.md
§9) may be used under **either** CC BY-SA 4.0 or MPL-2.0.

Brand, product and connector names belong to their owners (see
[Names and acknowledgments](README.md#names-and-acknowledgments)). They are used only to
say what a device works with, and imply no endorsement.
