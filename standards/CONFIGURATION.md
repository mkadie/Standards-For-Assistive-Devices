> **Proposed, not yet reviewed by the author** (first draft, Dec 25, 2026). **Nothing here has
> been built.** The Sip-N-Puff's firmware today has the settings file and no lock.

# Configuration and its lock — draft 0.1

How a device is set up, and how that can be protected. It grows out of rule 10 of
[HID-BASIS.md](HID-BASIS.md): **settings live in a human-readable text file**. The lock is part
of that file, not a separate system. Why, how much, and what a repairer may do are in
[SECURITY.md](SECURITY.md).

## 1. In short

1. The settings are one text file. Any computer and any text editor can change them.
2. **Security is a line in that file**: `security = off` or `on`.
3. **On** means that the file cannot be reached until someone gives a password or key. Then it
   opens in the same text editor as before.
4. The device itself always works, locked or not.
5. The lock can live on a small memory chip of its own, the **lock box**, which a repairer can
   read and change with tools they probably already own.

## 2. The settings file

| rule | |
|---|---|
| UTF-8 text, one `name = value` per line, `#` starts a comment | MUST be readable without special software. `settings.toml`, `config.txt` and similar all qualify |
| Comments that explain each setting and its units | SHOULD. The next reader may be a stranger, years from now |
| A setting that is missing or wrong falls back to a safe value, and the device says which | MUST. A typing mistake may not stop a device |
| Secrets (Wi-Fi passwords) and records (logs) in **other** files | SHOULD, so that settings can be shared, copied and rescued |

## 3. Which devices need no lock

**Many never will, and that is compliant.** A lock costs its user something every time.

| device | lock |
|---|---|
| **Keyboards**, wired switches, joysticks, [soft keys](#7-soft-keys-and-other-simple-devices) | **none expected.** There is little in them to steal or spoil, and a keyboard nobody can fix is worse than one anybody can |
| ... unless it stores something private: typed text, macros holding a password, logs | then protect *that*, or better, do not store it |
| ... or is wireless | the radio's own pairing and encryption ([SECURITY.md](SECURITY.md) level S2). Still no lock on the settings |
| Sip-N-Puff | off when shipped; offered (§5) |
| Anything on a network that moves or carries things | on when shipped |

A device with no lock leaves the security lines out of its file altogether.

## 4. The lock in the file

```
# --- SECURITY ---
# off : anyone who plugs this in can change it.
# on  : a password is needed to change it. It always keeps working.
security = off

# To set a password, type it here, save, and unplug. The device scrambles it, keeps it
# somewhere else, and clears this line. Do not use a password you use anywhere else.
new_password =

# The device writes RECOVERY-CARD.txt on this drive. Print it, keep it safe, then type yes.
# The lock does not start until you do.
card_is_safe = no
```

1. **Setting a password needs only a text editor.** No program to install, which matters on a
   school or clinic computer.
2. The device MUST remove the password from the file at its next start and keep only a salted,
   scrambled form (§6.1). Traces may stay in the flash memory for a while, and in the
   computer's backups. That is why the comment says not to reuse one.
3. The lock MUST NOT start before `card_is_safe = yes`: no lock without a spare way in.
4. **Opening it:** give the password in any way the device offers, for example typed over the
   USB cable or as the user's own pattern of input. The device restarts **with the file
   showing**. Unplugging locks it again.
5. Turning it off is `security = off`, while it is open.

### 4.1 Hidden, or encrypted as well?

A device has to start on its own, with nobody there to type a password. **So it must be able to
read its own settings, and if they are encrypted, the key is in the device too.** That decides
what encryption is worth:

| | keeps out | does not keep out |
|---|---|---|
| **Hidden**: the drive does not appear | every computer it is plugged into, and casual hands | someone who opens the case |
| **Hidden and encrypted**, key beside the file | almost nobody more | the same |
| **Hidden and encrypted, key in the lock box** | someone who copies only the main memory, or finds the board without the box | someone with both |

**Proposed:**

* **Settings: hide, do not encrypt.** They are not secret, and they are what rescues the user.
  If a key is lost, years of adjustment are lost with it.
* **Private things** (logs, recordings, Wi-Fi passwords): MAY be encrypted, with the key in the
  lock box. If the box goes, they go, and that is right.
* A device MAY encrypt settings too, if its user asks. It MUST then keep a readable copy that
  the recovery card or the box can open, and say plainly what losing both means.

## 5. The Sip-N-Puff

The [Sip-N-Puff](https://github.com/mkadie/SipNPuff) is a CircuitPython device. Plugged in, it
shows a drive named CIRCUITPY that holds `config.txt` (56 settings, well commented) and its
program. This is how the lock would work on it. **Shipped state: off, exactly as today.**

### 5.1 Step one: as it is, no new parts

| part of the lock | what does it on this device |
|---|---|
| hide the drive | `storage.disable_usb_drive()` in `boot.py`, which runs before USB starts |
| hide the console | must be closed too, since anyone could change files by typing there. A second serial channel stays, only to receive the password |
| keep the scrambled password | `microcontroller.nvm`, a small memory outside the drive that keeps its contents without power. Editing or erasing the drive does not touch it |
| scramble it | `hashlib` has SHA-256 |
| take the password | typed over the USB cable, **or sipped and puffed** |
| show the file once | a mark in the same memory, read and cleared by `boot.py` at the next start |

**A normal day, lock on.** Plug it in: it is a mouse or a switch, as always. No drive appears.

**Changing something.** Give the password. It restarts and CIRCUITPY appears. Edit `config.txt`,
save, unplug. Locked again.

**A pattern of breath as the password.** The device tells apart sip, puff, double sip and double
puff. Eight of them in a row give 4⁸ = 65,536 patterns. With growing waits after wrong tries
that is enough for a device someone must hold. The user can then open it with nobody's help.
It needs a way to say "I am about to give my password", so that ordinary use is not taken as
guessing.

**What it does not stop.** Starting the board in safe mode, with a button on the board at the
right moment, skips `boot.py` and shows the drive. The lock is therefore only as good as the
case. This is the **locksmith's way**, already built in: open the case, safe mode, turn the lock
off. What is missing is the notice to the user, which a changed program could leave out.

*Before building it:* a mistake in `boot.py` can shut out its own developer.
[Adafruit's guide](https://learn.adafruit.com/customizing-usb-devices-in-circuitpython/circuitpy-midi-serial)
advises a button that skips the hiding. Test it on a spare board first.

### 5.2 Step two: a lock box

A memory chip (EEPROM) on a small board of its own, **inside the case**, on the I2C connector the
Sip-N-Puff already has (STEMMA QT, the same as Qwiic).
[Adafruit's 24LC32 board](https://learn.adafruit.com/adafruit-24lc32-i2c-eeprom-breakout-32kbit-4-kb/overview)
fits: 4 KB, address 0x50, no soldering. The Sip-N-Puff's 56 settings take about 1.5 KB with the
comments left out, so both fit: the lock **and a copy of the settings**.

That copy may be the best reason to have one:

> **The box is the person's setup.** If a Sip-N-Puff breaks, move the box to a new one, and the
> new one behaves like the old.

## 6. The lock box standard

For any device, not only the Sip-N-Puff.

| | |
|---|---|
| chip | 24-series I2C EEPROM, 4 KB or more, at 3.3 V |
| address | 0x50. Outside the block for input devices ([I2C-ADDRESSES.md](I2C-ADDRESSES.md)), so a host never takes it for one |
| connector | 4-pin Qwiic / STEMMA QT, on a board that **unplugs**, inside the case |
| content | **text**, readable by eye in any EEPROM program |

### 6.1 What is written in it

```
LOCKBOX 1
device = Sip-N-Puff
help = https://github.com/mkadie/SipNPuff
# To remove the lock, change the next line to: security = off
security = on
keyholder_1 = 4000 9f86d081884c7d65 e3b0c44298fc1c149afbf4c8996fb924...
keyholder_2 = 4000 2c624232cdd22177 ...
card = 1 a591a6d40bf42040 ...
[settings]
puff_on_kpa = 1.00
output_mode = mouse
END
```

*(The scrambled values are made up.)* Each line of a keyholder is: how many rounds, the salt,
and the result of PBKDF2 with SHA-256, a published method. The number of rounds is chosen so that
one try takes about a second **on that device**; it is stored, so it can grow later.

### 6.2 Louis's bench

1. Open the case. Unplug the lock box board.
2. Plug it into a reader: any small board with a Qwiic or STEMMA QT socket, or an EEPROM
   programmer. The common CH341A type
   [costs as little as $3](https://github.com/setarcos/ch341prog), and many who repair
   computer boards have one. **Check that the programmer gives 3.3 V on its data lines, not 5 V.**
3. Read it, and **save the copy**. The settings are now safe whatever happens.
4. Change `security = on` to `off`, write it back, and plug it in.
5. The device starts, says "the lock was removed", and waits for the user to acknowledge it.

**Can Louis read the old password?** Not directly: it is scrambled. But a short PIN can be
guessed quickly by a computer that has the chip's contents. So a thief with the open case could
too, and **the PIN must not be one used elsewhere**. Changing it is the right way, not finding it.

### 6.3 What the device does

| it finds | it does |
|---|---|
| the box as it left it | carries on |
| a box changed elsewhere | obeys it, and **tells the user** until they acknowledge it. It knows, because it keeps a fingerprint of the last contents in its own memory |
| **no box, or an unreadable one** | keeps working on its own copy of the settings. The lock stays on for 10 minutes, announced (proposed), and then comes off |
| a box from another device | offers its settings; the user says yes or no |

The third row matters. Memory chips fail, and plugs work loose. **A dead lock box must never be a
dead end.** It also means that Louis needs no reader at all: unplug the box, wait, done.

**Not on an outside connector.** Anyone could then unplug it in passing. On the Sip-N-Puff the
same wires go to the display, the sensor and the outside expansion socket, so a gadget plugged in
outside could also read or change the box. A board made with this in mind should give the box its
own pair of pins.

*(The author's proposal in §6.4 would change this: discuss there.)*

**The strength of all this is the case.** For a Sip-N-Puff that is right. For a device that can hurt
someone, add the 24-hour wait and signed software of [SECURITY.md](SECURITY.md) level S3, and get
expert help: a chip that anyone can rewrite is not enough there.

### 6.4 For discussion: the chip holds the key, and is easy to read from outside

> **Proposed by the author, Dec 25, for discussion. Not decided.** Comments are welcome as an issue or on
> the pull request.

**The proposal.** The memory chip holds the **key** to the device's settings, and a repairer can read it
with an ordinary external reader, easily, without taking the device apart.

**Why it is attractive.** Louis needs no trick and no waiting. A family can keep a copy of the key in a
drawer. If the board dies, the key and the encrypted settings can both be moved. And there is one method for
every device.

**What it costs.** *Easy for Louis is easy for anyone holding the device.* A $3 reader and a minute are
enough. So it keeps out networks, borrowed computers and casual hands, and not someone alone with the device.
For a Sip-N-Puff that is probably the right bargain. For a robot on Wi-Fi it is not enough by itself.

**Where the chip could be:**

| | reading it | who else can | if it is lost or fails |
|---|---|---|---|
| **A. Inside the case**, unplugs (§6 as written) | open the case | someone with a screwdriver and time | the lock comes off after a wait |
| **B. At a small service socket**, under a cover, on its own pins | lift the cover, plug in the reader | anyone who has the device for a minute | as A |
| **C. It *is* the key**: a small plug kept apart from the device, like a house key | plug it into any reader | nobody, unless they have the plug | another copy, or the locksmith's way |

**A way to get both: read outside, write inside.** These chips have a *write protect* pin. If the
outside socket can only read, Louis or the family can read the key there and unlock in the normal way.
Changing or removing it still means opening the case. A stranger can then learn the key but cannot quietly
replace it.

**What C cannot do.** The device must start by itself, with the plug in a drawer. So the key to its own
settings has to be in the device as well, and C can control *changing* the settings but not encrypt them
against someone who has the board (§4.1).

**A starting point for the discussion** (drafted by Claude, not the author's decision): B, read-only from
outside, for devices like the Sip-N-Puff; A for anything that moves by itself; C as an extra for whoever
wants a key they can hold.

**Questions**

1. Is "anyone holding it for a minute can read the key" acceptable for a Sip-N-Puff? For which devices not?
2. Should the outside socket be read-only?
3. The key itself, readable? Or only a scrambled password, so that Louis can replace it but not learn it?
4. If the chip holds a key, are the settings then encrypted (§4.1)? What rescues them if chip and copies are
   all gone?
5. One socket for all devices: which connector, which pins, 3.3 V only? What happens when the reader powers
   the chip while the device is on? *(Two things driving the same wires can upset both. Its own pins, and a
   device that lets go of them when the cover is off, are one answer.)*
6. Should the device tell its user that the key was read? It can notice a cover opening, not a reading while
   it is off.
7. Does a school, clinic or shared home need more than this?

## 7. Soft keys and other simple devices

Soft, air-filled or foam keys for people who cannot use a hard one are simple input devices:
**no lock**. If they share a Sip-N-Puff's electronics, they share its choice, off when shipped.

## 8. Adapting to the user

*(The author, Dec 25: an adaptive option in which the device learns from the user, perhaps with an
interactive first calibration, and then adapts to changes in the surroundings, in the user's condition,
or even in their mood. Proposed; not built.)*

An option for any device that turns something continuous (breath, a squeeze, a lean, a gaze) into an
action. The first use is the arm that rests on a soft key.

```
# --- ADAPTING ---
# off       : the numbers in this file are used as they are.
# calibrate : learn once, when asked. Then stay put.
# on        : learn once, then keep following slowly, inside the limits below.
adaptive = off
adapt_least_kpa = 0.3      # never react to less than this
adapt_most_kpa  = 5.0      # never ask for more than this
```

### 8.1 The first calibration

Ten to thirty seconds, led by the device with sound, light or a screen, in the user's own time:

| it asks | it learns |
|---|---|
| "Rest, as you normally would" | the weight of a resting arm, and how much it shakes: the new zero |
| "Press gently, a few times" | the threshold, set between rest and a gentle press |
| "Press as hard as is comfortable" | the range, for controls that use more than on and off |
| "Hold ... and let go" | whether holding and letting go are easy, and how long is a hold |

The user may stop at any point, and what was learned so far is offered. Then they **try it, and say yes or
no**. Without a yes, nothing changes.

### 8.2 Following along

| what changes | how fast it follows |
|---|---|
| the surroundings: warmth, air pressure, a slow leak, a shifted cushion | **zero** moves over seconds to a minute, and only while the signal is steady |
| the user: tired, a bad day, a new medicine, excited or low | **the threshold** moves over many presses, a little at a time |
| the user's ability over months | it stays inside the limits, and the device suggests a new calibration |

**It follows how the user presses, not how they feel.** It MUST NOT name a mood or a condition, or tell
anyone else about one. A user may keep named sets of their own, such as "tired day", and pick one.

### 8.3 The rules

1. **Off when shipped**, unless the device cannot work without it.
2. **It MUST NOT take away control.** The limits in the file hold, always. If presses stop arriving, it
   goes back to the last calibration the user said yes to.
3. **It never overwrites what a person wrote.** Learned numbers go in a file of their own, `learned.txt`,
   just as readable, with the date. Delete it, and the device is as before.
4. **One step back is always possible**, by the user's own means.
5. **It does not learn from a storm.** A long, hard or very fast burst, such as a spasm or seizure, is left
   out.
6. **Easier is not always better.** Following a tired hand down makes accidental presses likelier. When both
   cannot be had, the user chooses which matters more.
7. A locked device still adapts, inside its limits: that is use, not a change (§1).
8. **Learned numbers say something about a person's health.** They stay on the device unless the user
   agrees otherwise. Collecting them for research needs its own consent: see the
   [Squeeze First](https://github.com/mkadie/Assistive_Device_Studies/blob/main/studies/squeeze-first/README.md) proposal.

**A slow decline is worth knowing.** A device that quietly makes up for it also hides it. It SHOULD let the
user see how the numbers have moved, and leave to them whom to tell.

## 9. Open points

1. **Where the key lives and who can read it (§6.4), and whether the settings are encrypted (§4.1).** The
   author proposes a chip that holds the key and is easily read from outside. For discussion.
2. How a password is typed over USB with no program to install. A web page that talks to serial
   ports works in some browsers only.
3. Whether giving a breath password can be told reliably from ordinary use.
4. How the user learns that the lock was removed, on a device with one light and no screen.
5. Rounds for PBKDF2 on an RP2040 or RP2350: to be measured. The 4000 above is a placeholder.
6. A size and shape for the lock box board, and a mark so that a repairer knows it.
7. Copying a person's setup is also copying a person's data. Should moving a box ask first?
8. Several devices, one box? Or one per device?
9. Repeated writing wears an EEPROM out: write only on a change.
10. How fast is slow, for §8.2? To be learned from the first squeeze study.
11. How a device with no screen leads a calibration for someone who cannot hear.
12. Whether `learned.txt` goes into the lock box copy.

## 10. Sources

Opened Dec 25, 2026.

| source | used for |
|---|---|
| [SipNPuff](https://github.com/mkadie/SipNPuff): `config.txt`, `hardware_config.py`, the schematic notes | what the device does today. Sizes counted from its `config.txt` |
| CircuitPython: [storage](https://docs.circuitpython.org/en/latest/shared-bindings/storage/index.html), [nvm](https://docs.circuitpython.org/en/latest/shared-bindings/nvm/index.html), [microcontroller](https://docs.circuitpython.org/en/latest/shared-bindings/microcontroller/index.html), [hashlib](https://docs.circuitpython.org/en/latest/shared-bindings/hashlib/index.html), [aesio](https://docs.circuitpython.org/en/latest/shared-bindings/aesio/index.html) | what a CircuitPython board can do. `aesio` offers AES for the optional encryption. *Not every board includes every module: check the Pico 2 build* |
| [Adafruit: hiding CIRCUITPY](https://learn.adafruit.com/customizing-usb-devices-in-circuitpython/circuitpy-midi-serial) | `boot.py`, and safe mode as the way back |
| [Adafruit 24LC32 board](https://learn.adafruit.com/adafruit-24lc32-i2c-eeprom-breakout-32kbit-4-kb/overview) | size, address, connector |
| [ch341prog](https://github.com/setarcos/ch341prog) | CH341A programmers handle I2C memory, and the price. *The 5 V warning is general knowledge, not from this page* |

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-25 | §6.4: a chip that holds the key and is easily read from outside, put forward for discussion | The author's proposal |
| 2026-12-25 | Section 8, adapting to the user, added; later sections renumbered. *Not yet reviewed by the author* | The author: put the resting arm under an adaptive option that learns from the user |
| 2026-12-25 | First draft | The author: security belongs in the configuration standard, as part of the human-readable text file; describe it for the Sip-N-Puff; a separate EEPROM that a repairer can read; keyboards need none |
