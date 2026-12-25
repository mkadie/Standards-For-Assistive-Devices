> **Proposed, not yet reviewed by the author** (first draft, Dec 25, 2026). The wait times,
> levels and the description record are proposals to argue with.

# Security and recovery — draft 0.1

How an assistive device keeps bad actors out **without ever locking its user out**.

**Security is optional and recommended.** A device may comply with these standards and have
no lock at all. But the parts belong together: **a device that offers a lock MUST offer the
way back in** (§5). MUST, SHOULD and MAY have their usual standards meaning.

**How a lock is set and stored** is part of the settings file: [CONFIGURATION.md](CONFIGURATION.md).
This document says why, how much, and how a repairer gets in.

## 1. In short

1. **Two things can go wrong**: a stranger gets in, or the user is shut out. For most
   assistive devices the second is likelier and does more harm.
2. **A lock guards changes, never use.** Nobody types a password to sip, puff, or stop a
   robot.
3. **How much security depends on reach and harm** (§3). Who can get at it: someone holding
   it, someone nearby, or anyone on a network? And what could they do?
4. **Every lock has a locksmith.** Someone with the device in their hands, free published
   instructions and cheap tools can always get it working for its user again (§5). They need
   no permission from the maker, who may be gone.
5. **The locksmith's way is open, and it is never secret, silent or remote.**

## 2. Who we are designing for

**The person with the sip-and-puff.** Someone with ALS set a password years ago. The device
is built into their bellows and just as they like it. They can no longer use their joystick
and need a motion sensor (IMU) added instead. They have forgotten the password, and the helper
who wrote it down is gone. *They must be able to get that sensor.*

**The person with the robot.** Robot Helper Monkey (RHM), an imaginary
household robot from a sibling project not yet public, is on the Wi-Fi. *Nobody next door may tell it to put
salt in the lemonade.*

**Louis.**[^louis] The good actor: a repairer with skill, patience and no connection to the
maker. *Louis must be able to help both of them.*

**The person who should not have access.** A stranger on the network, a thief, a prankster,
or, uncomfortably, sometimes a person in the home. A rule that says "whoever holds it, owns
it" gives a controlling carer everything. So Louis's way in is always **visible to the user**.

**The maker who has gone.** Makers of the Argus II bionic eye wound down support, and people
were left with implants nobody would upgrade
([IEEE Spectrum](https://spectrum.ieee.org/bionic-eye-obsolete)). Any security that needs the
maker's server or approval fails its user on that day.

## 3. How much security?

### 3.1 The levels

Each level includes the ones before it.

| level | name | what it means |
|---|---|---|
| **S0** | **Open** | Whoever can physically connect may change it. Nothing can be changed by radio or network |
| **S1** | **Locked** | Changes need a password, PIN or key. Use does not |
| **S2** | **Paired** | Everything by radio or network is encrypted, and only with devices paired by someone who was present |
| **S3** | **Guarded** | Also: updates are checked, important changes are announced, and stopping works without any of it |

### 3.2 Choosing: reach and harm

| who can reach it | a nuisance | loses control or privacy | someone could be hurt |
|---|---|---|---|
| only with special hardware, by touch | S0 | S0 | S0, offer S1 |
| by touch: a cable, a button | S0 | **S0, offer S1** | S1 |
| nearby, by radio | S2 | S2 | S3 |
| from anywhere on a network | S2 | S2 | **S3** |

This table is what a device SHOULD ship with. The user, or someone they choose, MAY turn it
up or down. Turning it down to S0 or S1 also turns off changes and commands by radio.

| device | reach | recommended when shipped |
|---|---|---|
| Keyboards, plain switches, joysticks, soft keys, on a wire | USB cable | **S0, and no lock need ever be offered** ([CONFIGURATION.md](CONFIGURATION.md) §3) |
| Sip-N-Puff | USB cable | **S0**. Offer S1 ([how](CONFIGURATION.md#5-the-sip-n-puff)) |
| The same with Bluetooth on | nearby | **S2**: Bluetooth's own pairing and encryption, with a code to compare or type where the device can. Pairing with no code cannot tell who is pairing, so allow it only for a short time after a button press |
| Robot Helper Monkey | Wi-Fi | **S3** |
| Neurally controlled arm set up only with a special programmer, by touch | hands and special hardware | **S0**, and the programmer must stay available (§5.4) |
| The same arm with Wi-Fi added | network | **S3** |

**Why the arm needs less than the monkey.** What protects it is that nobody can reach it from
across the street. That it needs *special* hardware is weaker protection than it looks:
hardware can be bought or copied. A programmer that works by radio from across a room is
"nearby", not "by touch".

Rule 11 of [HID-BASIS.md](HID-BASIS.md) still holds: these standards are not for
safety-critical control, and an S3 lock does not make a device safe.

### 3.3 Is a physical connection enough for the Sip-N-Puff?

**Yes, as the default.** An attacker must be in the room with the user, and a lock would cost
the user more than it saves. Two honest limits:

1. **"A physical connection" means every computer it is ever plugged into.** The Sip-N-Puff's
   settings and its program are files on a USB drive that appears on each one. A computer with
   malicious software, at a school or a clinic, could change them, and the device also types as
   the user. **Cheap fix, recommended:** the drive and the console stay hidden unless a button
   is held while plugging in. In CircuitPython a few lines in `boot.py` do this.
2. **On this hardware a password only stops casual changes.** Someone with the board can start
   it in safe mode, which skips `boot.py`, or load new firmware. We should say so and not sell
   it as a vault. It is also good news: **Louis already has a way in.**

Someone in a shared house or a school may still want S1, so it is offered.

## 4. Locks people can live with

1. **Never lock use.** With the lock on, the password wrong, or a recovery running, the device
   MUST keep working as it is set up.
2. **Stopping is never locked.** Anyone, paired or not, MUST be able to stop a machine that
   moves, by a control on the machine. Starting it is what needs permission.
3. **No shared default passwords.** A lock has no password until the user sets one, or it has
   one unique to that device. ([ETSI EN 303 645](https://www.etsi.org/deliver/etsi_en/303600_303699/303645/),
   the consumer device security standard, requires the same.)
4. **No lock without a spare.** Setting up a lock MUST NOT finish until a second way in exists:
   a recovery code that has been printed or saved, or a second keyholder.
5. **Wrong guesses cost time, never the device.** Waits grow after each wrong guess, up to an
   hour (proposed). They MUST NOT end in erasing or permanently locking it. (NIST has a
   password stop working after at most 100 wrong guesses in a row. We differ on purpose. At
   one guess an hour, trying every 6-digit PIN takes over a century.)
6. **No rules that make passwords harder to remember**: no forced symbols, no forced changes.
   NIST's guidelines for US government systems forbid both
   ([SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html)). It asks for 15 characters
   where a password is the only protection, which suits accounts on a network. For S1, where
   the attacker must hold the device, a 6-digit PIN with growing waits is proposed as enough.
7. **The user can enter it their own way.** If the user sips and puffs, a pattern of sips and
   puffs SHOULD be able to unlock it. A lock its user cannot open without help is a lock
   against its user. No time limit on entry.
8. **More than one keyholder**, each with their own password or key, so that one helper can
   leave without everyone changing.
9. **Secrets are stored scrambled** (salted and hashed with an established function), never as
   plain text, and MUST NOT be shown, logged or sent.
10. **Never send a password over an unencrypted radio, or over I2C.** A USB cable is
    acceptable. Use established methods (Bluetooth's own pairing, TLS, Matter). **Do not
    invent encryption.**
11. **Settings and private data are different things.** Breath thresholds and mappings are
    needed to rescue the user. Logs, recordings, Wi-Fi passwords and pairings are private.
    Keep them apart, because recovery treats them differently (§5.3).

The I2C address command's unlock key ([I2C-ADDRESSES.md](I2C-ADDRESSES.md) §5) prevents
accidents. It is published, so it is not security.

## 5. The way back in

A device that offers S1 or higher MUST offer number 4, and SHOULD offer all four.

| | way in | who |
|---|---|---|
| 1 | the password, PIN or key | the user |
| 2 | another keyholder | a second person the user chose |
| 3 | **the recovery card**: a random code, printed, that works once and is then replaced | whoever has the card |
| 4 | **the locksmith's way**: physical recovery | Louis |

The recovery code SHOULD carry at least 64 random bits (NIST's figure): 20 digits, or a QR
code. Keep the card away from the device, not taped to it.

### 5.1 The locksmith's way

| it MUST | because |
|---|---|
| need the device in hand and **opened**, for example to press a button inside | it cannot be done from outside, or in passing |
| be **published free**, with the device's documents, with no account or agreement | the helper of the day must find it |
| need only free software and ordinary or low-cost tools | the user may have little money |
| need **no contact with the maker** | the maker may be gone |
| end in a **working device** whose user can set a new lock | that is the point |
| keep the device working while it runs | §4, rule 1 |
| **announce itself** by light, sound or screen while it runs, and show "the lock was removed on ..." afterwards until the user dismisses it; tell other keyholders where it can | this is what protects the user from someone in the home |
| never reveal the old password | people use them elsewhere |

A separate, removable memory chip, the [lock box](CONFIGURATION.md#6-the-lock-box-standard), is
proposed as the common way to do this on small devices.

It MUST NOT be a secret password or a master key. Those leak, and then every device is open.

### 5.2 The wait

Between pressing the button inside and the lock coming off there may be a wait, so that the
user can object. **Yes from the user, entered by their own usual control, ends it at once.**

| level | wait without the user's yes (proposed) |
|---|---|
| S1, S2 | none, up to 10 minutes |
| S3 | 24 hours, announced; the user or a keyholder can cancel |

A user who cannot answer at all is why the wait must end by itself.

### 5.3 What is kept

| kept, and SHOULD be offered as a file first | erased |
|---|---|
| sensitivity, mappings, timings, everything that makes it *theirs* | passwords, keys and pairings |
| the device's own calibration | Wi-Fi passwords |
| | logs and recordings, unless the user says to keep them |

So a thief gets a device with no secrets in it, and the person with ALS does not lose years of
adjustment.

### 5.4 Repair and upgrade, as well as rescue

Getting in is half of it. For a device at S1 or higher:

1. **Parts are not locked to one device.** A replacement motor, battery or sensor MUST work
   without the maker's approval. The device MAY report that a part changed.
2. **Updates can be checked and still belong to the owner.** At S3 a device SHOULD accept only
   signed updates, and the locksmith's way MUST let the owner **add their own signing key**.
   The device says when it is running software the maker did not sign.
3. **No one-way doors.** A maker MUST NOT burn in a setting that lets only the maker's software
   run, for ever. Some chips can do this: on the RP2350 such memory can be written once.
4. **Updates also work by cable**, with no network and no account.
5. **Diagnosis is readable** without the maker's tool.
6. **Say how long updates will come** (ETSI EN 303 645 requires publishing this), and when they
   stop, **publish what a repairer needs**: tools, documents, and any special programmer's
   design. For a device that needs special hardware, arrange this before it ships.

Signed updates stop a bad actor from replacing RHM's mind over the Wi-Fi. The owner's key lets
Louis improve it. Both are needed.

## 6. What Louis is asked to do

A locksmith is trusted because of how they work, not because locks are secret. **There is no
licence or approval here, on purpose**: a gate has a gatekeeper, and that is the problem we
are avoiding. These are published good practice:

1. **Ask the user**, directly, in the way they communicate, and give them time. Not only the
   carer. If they cannot answer, ask whoever has the legal authority to decide for them.
2. **Be sure it is their device.** If something seems wrong, stop.
3. **Save the settings first.** Take photographs before opening it.
4. **Try the gentler ways first**: another keyholder, the recovery card.
5. **Do the work with the user or someone they trust present.**
6. **Test it with the user**, not only on the bench.
7. **Leave no key behind.** The user sets the new password after you, and has a new card.
8. **Write down** what was done, when and why, and leave it with the user.

**The law, briefly, and not as advice.** In the United States, a copyright rule in force now
allows getting past software locks when needed to diagnose, maintain or repair a medical
device, or a device made for consumers that one lawfully acquired
([37 CFR 201.40](https://www.ecfr.gov/current/title-37/section-201.40), (b)(15) and (17)).
Those exemptions are reviewed every three years. Colorado has required makers of powered
wheelchairs to supply parts, software, tools and manuals since 2023
([HB22-1031](https://leg.colorado.gov/bills/hb22-1031)). Elsewhere, check. A device that
follows this document never needs an exemption, because its way in is published.

## 7. Worked examples

### 7.1 The forgotten password

1. The device still works. Nothing is urgent, and nobody is cut off while help is found.
2. Nobody has the card. Louis finds the instructions in the project's public repository.
3. He asks the user, who answers with the device itself: two puffs for yes.
4. He copies the settings file, opens the case and holds the inside button while plugging it
   in. The light blinks to say the lock is coming off.
5. The lock is gone. Thresholds, timings and mappings are as they were. The old password was
   never shown.
6. He adds the IMU, turns it on in the settings, and they adjust it together.
7. The user chooses: no lock this time, or a new one with two keyholders. A new card is printed.

**What would have failed:** ten wrong guesses erasing the device; a reset that also wiped the
thresholds; a reset code only the maker could issue.

### 7.2 The salted lemonade

| attempt | what stops it |
|---|---|
| A stranger on the Wi-Fi sends "fetch the salt" | S2: not paired, not heard |
| They replay yesterday's real message | S2: established encryption refuses repeats |
| They push a new "update" where sugar means salt | S3: unsigned, refused |
| A visitor uses the unlocked screen | S1 guards what RHM *believes* (what is in which jar); jobs that matter ask first |
| Someone breaks the Wi-Fi | RHM holds still; it is still stoppable by hand |
| **Someone swaps the jars** | **Nothing here.** No password can taste. RHM might read the label aloud, and the user can take a small sip |

The last row is the useful one. Security keeps strangers from changing RHM's mind. It does not
make RHM right.

### 7.3 Louis repairs and improves RHM

He opens it, presses the inside button and starts the 24-hour wait. RHM says so aloud and on
the screen. The user picks "yes", and the wait ends. Louis fits a new wrist motor, which works
because parts are not locked. He adds the owner's signing key, loads improved software by
cable, and RHM shows "running the owner's software". They pair the user's tablet again and
print a new card.

## 8. Saying it: the security record

Proposed as record **0x10** of the full description ([DESCRIPTOR.md](DESCRIPTOR.md) §2.2), so
that a host can tell the user, and Louis, where they stand. It MUST be readable while the
device is locked, and holds no secrets.

| byte | content |
|---|---|
| 0 | level now, 0 to 3 |
| 1 | highest level offered, 0 to 3 |
| 2 | ways back in: bit 0 another keyholder, 1 recovery card, 2 physical, settings kept, 3 physical, everything erased |
| 3 | state: bit 0 locked now, 1 recovery running, 2 recovered and the user has not yet seen the notice, 3 running software not signed by the maker |

A missing record means "not stated", which a host shows as S0.

## 9. What each part of the chain does

| part | its duty |
|---|---|
| the device | the levels, locks and recovery above |
| the interface ([INTERFACES.md](INTERFACES.md)) | wires inside or beside the device (USB, I2C, serial, 3.5 mm) carry no security of their own and need none for S0 and S1. **Radio and network interfaces MUST pair and encrypt**, or not be used for commands or changes |
| the library ([USB_All_Transports](https://github.com/mkadie/USB_All_Transports)) | a network transport that has no pairing refuses to leave the computer it runs on |
| the host | shows the security record; asks before trusting a new keyboard-like device where it can |
| the documents | the locksmith's page, with the design files |

## 10. Open points

1. Are the waits right? 24 hours is long for someone who needs help now, and short if they are
   away.
2. **The carer problem.** An announcement helps only a user who can notice it and act. What
   else would, without giving someone a way to refuse the user help?
3. Should a user be able to turn off physical recovery altogether? *Proposed: no.* They will be
   a different person in ten years, with a different body.
4. A voluntary directory or training for locksmiths, with no power to exclude?
5. The commands to unlock and start recovery, on USB, serial and Bluetooth. Setting a password
   is done in the settings file ([CONFIGURATION.md](CONFIGURATION.md) §4).
6. Whether S3 needs a tamper-evident seal.
7. What a person does when a device has been recovered without their agreement.
8. Law outside the United States. In the EU, the
   [Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act)
   applies in the main from 11 December 2027; does it reach open-source makers? For medical
   devices, the FDA has its own
   [cybersecurity guidance](https://www.fda.gov/medical-devices/digital-health-center-excellence/cybersecurity).
9. All of this needs review by a security professional, and by people who use these devices.
   It has had neither.

## 11. Sources

Opened Dec 25, 2026.

| source | used for |
|---|---|
| [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html) | password rules, growing waits, 64-bit recovery codes used once. Written for online accounts; we borrow from it |
| [ETSI EN 303 645 V3.1.3](https://www.etsi.org/deliver/etsi_en/303600_303699/303645/03.01.03_60/en_303645v030103p.pdf) | no shared default passwords (5.1-1), checked updates (5.3-10), published support period (5.3-13), working without a network (5.9-2) |
| [37 CFR 201.40](https://www.ecfr.gov/current/title-37/section-201.40) | repair exemptions |
| [Colorado HB22-1031](https://leg.colorado.gov/bills/hb22-1031) | powered wheelchair repair. *Summary read, not the full act* |
| [IEEE Spectrum on Argus II](https://spectrum.ieee.org/bionic-eye-obsolete) | users left without support |
| [CircuitPython storage](https://docs.circuitpython.org/en/latest/shared-bindings/storage/index.html), [Adafruit's guide](https://learn.adafruit.com/customizing-usb-devices-in-circuitpython/circuitpy-midi-serial) | hiding the drive, and safe mode skipping `boot.py` |
| [RP2350 hacking challenge results](https://www.raspberrypi.com/news/security-through-transparency-rp2350-hacking-challenge-results-are-in/) | with the chip in hand, experts got past its protections. So S1 should not promise a vault |
| [Matter commissioning](https://developers.home.google.com/matter/primer/commissioning) | an existing way to pair with a code from the device |
| [Louis Rossmann](https://en.wikipedia.org/wiki/Louis_Rossmann) | who he is |

The levels, the table in §3.2, the wait times and the locksmith's practice are our own
reasoning.

[^louis]: Named after [Louis Rossmann](https://en.wikipedia.org/wiki/Louis_Rossmann), repair
    technician and right-to-repair advocate. We are big fans of his right-to-repair work, and
    we are using some of what he has ranted about to help codify our standards. He is not
    involved in this work and has not endorsed it.

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-25 | First draft | The author's request: security as an optional, recommended part of the standard; convenience weighed against it; a way back in for good actors |
