> **Reviewed by the author on 2026-12-20** ([Revision history](#revision-history)). A review may or may not have been sufficient.

# I2C addresses — draft 0.2

*Part of the [Assistive Device Communication Standards for Interoperability](../README.md), under the interfaces ([INTERFACES.md](INTERFACES.md)); used by the Open Input Report
([OIR-I2C.md](OIR-I2C.md)). Status: the **block 0x64–0x67, default 0x64, is decided** (author, 2026-12-04); the details of the set-address command (§5) and automatic assignment (§6) are still draft for review.
Licence: CC BY-SA 4.0 ([LICENSE.md](../LICENSE.md)).*

## 1. Summary

* **Standard block: 0x64, 0x65, 0x66, 0x67.** Default **0x64**. *Decided by the author, 2026-12-04.* It is the quietest group
  of addresses on hobby I2C buses: there are no defaults there from Pimoroni, SparkFun,
  Arduino Modulino or Seeed, and it holds no SMBus or I3C reservation (§3). One default is
  known there: the ATSHA204A authentication chip, found on some boards, answers at 0x64
  (§3.2). A device that meets one moves by jumper or by command (§4, §5) *(corrected
  Dec 20)*.
* **Adjustable, so devices do not collide.** Up to four devices on one bus can pick
  addresses in the block by hardware (two jumpers or a setting), with no software (§4).
* **Soft-coded too.** A safe "set address" command stores any legal address in the
  device. This covers more than four devices, or a clash with something else on the bus
  (§5).
* **Ready for automatic assignment later.** A unique ID and an "identify by pressing"
  step are reserved, so a future version can assign addresses on its own, the way SMBus
  ARP and I3C do (§6).
* **Addresses are scarce, and conflicts are common.** I2C has only 128 seven-bit
  addresses, some of them reserved (§2), and many parts share the same few. That is part
  of why this standard brings in the SAE J1939 idea of a unique ID with an address that
  can change, which gives a way to resolve such conflicts (§5, §6). *(author, Dec 19)*
* **Replaces the draft's 0x42–0x45.** That range is far busier than we thought (§3.3).
  0x42 stays only for the Sip-N-Puff's version 1 report (§7).

## 2. What is already reserved

| address | use | source |
|---|---|---|
| 0x00–0x07 | general call / START byte, CBUS, other bus formats, future use, high-speed master codes | NXP UM10204; SMBus 3.1 Table 17 |
| 0x78–0x7F | 10-bit addressing, device ID, reserved | same |
| 0x08 | SMBus host (Host Notify) | SMBus 3.1 |
| 0x09–0x0B | smart battery charger, selector, battery | SMBus 3.1 |
| 0x0C | SMBus Alert Response Address | SMBus 3.1 |
| 0x28, 0x37 | PMBus zone read / write (formerly ACCESS.bus) | SMBus 3.1 |
| 0x2C, 0x2D, 0x40–0x44 | reserved in earlier SMBus versions (LCD, backlight, PCMCIA, VGA) | SMBus 3.1 |
| 0x48–0x4B | SMBus prototype addresses, not for production parts | SMBus 3.1 |
| 0x61 | SMBus Device Default Address (ARP) | SMBus 3.1 |
| 0x3E, 0x5E, 0x6E, 0x76, 0x7A, 0x7C, 0x7E, 0x7F | the I3C broadcast address 0x7E and the addresses one bit away from it | Linux `drivers/i3c/master.c` |

`i2cdetect` scans 0x08–0x77 by default. So an assistive device MUST use an address in
0x08–0x77, and SHOULD avoid every reserved one above.

## 3. How busy the addresses are on Qwiic-style buses

### 3.1 Map

Sources: the Adafruit address list, SparkFun, Pimoroni, Arduino Modulino (library 0.7.0
as installed on the UNO Q), M5Stack and Seeed tables. Entries marked *(may require further review)* came from
memory, not a primary source.

| range | how common | main occupants |
|---|---|---|
| 0x08–0x0F | common | SMBus reservations; Pimoroni trackball 0x0A/0x0B; RGB potentiometer 0x0E; RGB encoder 0x0F; LC709203F 0x0B; MLX90393 |
| 0x10–0x14 | common | VEML7700, PA1010D, BMM150 0x10; Pimoroni encoder wheel 0x13; Modulino OptoRelay 0x14 |
| 0x15–0x17 | rare | Grove BMA400 0x15; SparkFun OTOS 0x17 *(may require further review)* |
| 0x18–0x1F | very common | accelerometers, MCP9808, Pimoroni IO expander 0x18, Modulino Buzzer 0x1E |
| 0x20–0x27 | very common | MCP23017 / PCF8574; **Pimoroni Qw/ST Pad 0x21/0x23/0x25/0x27**; BH1750 0x23; SparkFun Qwiic Joystick 0x20 |
| 0x28–0x2B | very common | VL53 time-of-flight 0x29, BNO055, NAU7802 0x2A |
| 0x2C–0x2F | rare | **Modulino Joystick 0x2C**; CAP1188 and PCT2075 alternates; digital pots |
| 0x30–0x3F | very common | Seesaw boards; MAX17048 0x36 (on many Feathers); AHT20 0x38; OLEDs 0x3C/0x3D; Modulino Pixels, Vibro, Knob, Buttons |
| 0x40–0x4B | very common | INA219/226, PCA9685, Si7021, **SHT4x 0x44**, ADS1115 0x48, Seesaw 0x49, BNO085 0x4A |
| 0x4C–0x4F | rare to common | EMC2101 0x4C; LM75 / PCT2075 alternates |
| 0x50–0x57 | very common | EEPROM / FRAM; Seesaw Gamepad QT 0x50; RTC 0x51 (on the Tufty's sensor stick); Nunchuck 0x52 |
| 0x58–0x5F | common | SGP30/40, MPR121, DRV2605, LPS22 0x5C, M5 CardKB 0x5F |
| 0x60–0x63 | common | MCP4725, ATECC608, SCD30 0x61, SCD4x 0x62 |
| **0x64–0x67** | **rare** | **alternates only** (§3.2) |
| 0x68–0x6B | very common | RTCs; MPU / ICM / LSM6 IMUs (**the Tufty's sensor stick 0x6A**) |
| 0x6C–0x6F | rare to common | SparkFun Qwiic Button 0x6F (its jumpers reach 0x60–0x6F) |
| 0x70–0x77 | very common | multiplexers (Modulino hub), HT16K33, BME280 / BMP 0x76/0x77 |

**No run of 8 consecutive addresses is free.** The best is a block of 4.

### 3.2 The candidate blocks

| block | everything known there | verdict |
|---|---|---|
| **0x64–0x67** | ATSHA204 / ATSHA204A crypto-authentication chip (default 0x64; found on some boards) *(added Dec 19; checked Dec 20 against the ATSHA204A data sheet: the default I2C_Address byte is 0xC8, which is 0x64 as a 7-bit address)*; MCP4725A2/A3 DAC variants (uncommon); MCP9600 thermocouple amplifier (anywhere in 0x60–0x67 by jumpers); M5 BLDC and KMeter units (software-programmable) *(may require further review)*; SparkFun Qwiic Button jumper settings | **Decided (Dec 4).** One known default, the ATSHA204A; nothing else by default on an ordinary hobby bus |
| 0x2C–0x2F | Modulino Joystick 0x2C (by default, and it is an input device we may share a bus with); old SMBus reservations 0x2C/0x2D; CAP1188 / PCT2075 alternates | second choice |
| 0x14–0x17 | Modulino OptoRelay 0x14; Grove TB6612 0x14; BMA400 / CST816 touch 0x15 *(may require further review)*; SparkFun OTOS 0x17 *(may require further review)* | third choice |
| 0x08–0x0F | SMBus reservations, several Pimoroni input breakouts | rejected |

### 3.3 Why not 0x42–0x45 (the first draft)

| address | also used by |
|---|---|
| 0x42 | u-blox GNSS (default); some M5 units *(may require further review)*; old SMBus PCMCIA reservation |
| 0x43 | M5 8Angle *(may require further review)*; HDC1008 alternate; old SMBus reservation |
| 0x44 | **SHT40 / SHT45 / SHT31 humidity sensors (default)**, **Modulino Thermo (fixed)**, ISL29125, STMPE610/811; old SMBus VGA reservation |
| 0x45 | SHT31 alternate; some M5 and Grove units *(may require further review)* |
| all four | INA219 / INA260 / TMP006 / TMP007 alternates |

0x44 alone rules the range out: a humidity sensor is one of the most likely things to
share a Qwiic bus.

## 4. Choosing an address on the device (fixed and adjustable)

* A device MUST answer at **one** address at a time.
* It MUST come up at **0x64** unless it has been set otherwise.
* It SHOULD offer the four block addresses **by hardware** (two solder jumpers, a DIP
  switch, or a setting in its own menu): 0x64 + n, n = 0–3.
* It MUST **show its address at power-up**, in whatever way it can: blink an LED n + 1
  times, light LED n + 1 of a row (as the Qw/ST Pad does), show it on a screen, or beep
  it. A user with four identical devices must be able to tell them apart.
* It SHOULD let the user **force the default** at power-up, for example by holding an
  input or closing a jumper. A closed "default" jumper SHOULD also block software changes
  (as on the SparkFun Qwiic Button).
* Its info block (OIR §8) reports where the address came from (§5.3).

**Hosts:**

* A host MUST look for devices at all four block addresses.
* A host MAY have other addresses configured by the user, for soft-coded devices (§5).
* A host MUST NOT probe addresses outside the block on its own. Writing to an unknown
  chip can change its settings.

## 5. Soft-coded addresses (set by command)

For more than four devices, or to move away from a clash, the address can be stored in
the device.

### 5.1 The command

The host writes one transaction to the device's current address:

| byte | content |
|---|---|
| 0 | `A` 0x41: set address |
| 1, 2 | unlock key `O` `I` (0x4F 0x49): against accidents, not attackers ([SECURITY.md](SECURITY.md) §4) |
| 3 | new 7-bit address, or **0x00 = back to the default (0x64)** |
| 4 | the new address inverted (byte 3 XOR 0xFF) |
| 5 | CRC-8 of bytes 0–4, polynomial 0x07 (the SMBus PEC), initial value 0 |

The device MUST accept it only if all of these hold:

1. **Key and checks.** The key, the inverse and the CRC all match.
2. **Legal address.** The new address is in 0x08–0x77, and is not one of the reserved
   addresses in §2. Addresses in the block (0x64–0x67) are preferred.
3. **Armed.** Either the device has been on for less than 10 s, or the user is holding
   an input right now (on a sip-and-puff, a held sip). The user's press also says
   *which* of several identical devices is meant.
4. **Not locked.** No "default" jumper is closed.

### 5.2 Applying it

1. The device writes the address to non-volatile memory, with a validity mark and a
   CRC, *before* it moves.
2. It switches to the new address after the STOP of the command transaction.
3. It shows the new address (§4).
4. The host confirms by reading the info block at the new address. If that fails, the
   device is still at its old address, or at the default after a power cycle with the
   input held.

A corrupt or missing stored address MUST fall back to the default.

### 5.3 Reporting it

Info block byte 9 (spare until now) becomes **address source**:

| bits | meaning |
|---|---|
| 0–1 | 0 = default, 1 = hardware choice, 2 = stored by command, 3 = assigned automatically (§6) |
| 2–7 | reserved, 0 |

## 6. Automatic assignment (future)

Reserved now so that later versions need no breaking change:

* **Unique ID.** Command `U` 0x55: the next read returns 8 bytes of unique ID (for
  example the microcontroller's serial number). A device SHOULD answer it *(author, Dec 20;
  OIR-I2C.md §8)*.
* **Identify by pressing.** The armed-by-input rule (§5.1) already lets a host say
  "press the device you want to move", without any IDs.
* **Models to follow:** SMBus ARP (a 128-bit UDID, arbitration, assignment through 0x61)
  and I3C dynamic address assignment (`ENTDAA`). An OIR version 3 could do the same over
  plain I2C, using the unique ID. This is not in draft 0.2.

## 7. Migration from 0x42

* The Sip-N-Puff cap answers at 0x42 with report version 1 today. Hosts that support it
  (the Tufty's `capkit` and the game) SHOULD keep checking 0x42 for version 1 until the
  cap moves.
* The cap moves to 0x64 together with report version 2, as one contract change in both
  repositories (OIR §10).
* New devices start at 0x64.

## 8. Precedents

| precedent | how it changes addresses | taken |
|---|---|---|
| SparkFun Qwiic Button | address register stored in EEPROM, takes effect at once; jumpers override it and lock it | jumper override and lock |
| Adafruit Seesaw | address in the last EEPROM byte; the address pins add an offset; applied at reset | stored address |
| Arduino Modulino | a `C` `F` command with the new address; 0 restores the default; also through general call | 0 = default |
| Pimoroni Qw/ST Pad | 4 addresses by jumper; shown on its LEDs at start-up | showing the address |
| NXP UM10204 | general call 0x06 = reset and write the programmable part of the address | (not used: general call reaches every chip) |
| SMBus ARP, I3C | unique IDs, arbitration, a central assigner | §6, later |

## 9. Sources

* NXP [UM10204 I2C-bus specification](https://www.nxp.com/docs/en/user-guide/UM10204.pdf); SMBus [3.1 specification](http://smbus.org/specs/SMBus_3_1_20180319.pdf) (Table 17, §6.2.2, §6.6).
* Adafruit [I2C address list](https://learn.adafruit.com/i2c-addresses/the-list) ([data](https://github.com/adafruit/I2C_Addresses)).
* [M5Stack I2C addresses](https://docs.m5stack.com/en/product_i2c_addr); [Seeed I2C addresses](https://wiki.seeedstudio.com/I2C_And_I2C_Address_of_Seeed_Product); Pimoroni [pimoroni-pico](https://github.com/pimoroni/pimoroni-pico) breakout drivers and [tufty2350 qwstpad.py](https://github.com/pimoroni/tufty2350/blob/main/modules/common/qwstpad.py).
* SparkFun [Qwiic Button hookup guide](https://learn.sparkfun.com/tutorials/sparkfun-qwiic-button-hookup-guide/all); Adafruit [ATtiny817 Seesaw](https://learn.adafruit.com/adafruit-attiny817-seesaw); Arduino Modulino library 0.7.0 (`Modulino.h`, `AddressChanger.ino`).
* Microchip [ATSHA204A data sheet](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/ATSHA204A-Data-Sheet-40002025A.pdf) (configuration zone, I2C_Address).
* Linux [`drivers/i3c/master.c`](https://github.com/torvalds/linux/blob/master/drivers/i3c/master.c); [`i2cdetect.c`](https://git.kernel.org/pub/scm/utils/i2c-tools/i2c-tools.git/plain/tools/i2cdetect.c).

## 10. Open points

* **The address pool** *(open; item 13 of the Dec 11 review; author, Dec 20)*. The block has
  four addresses, up to ten devices may share a bus (OIR-I2C.md §3), and a host must not
  probe outside the block (§4). A fifth device therefore needs an address that the user
  has given the host (§5). Whether the standard should name a fixed list of further
  addresses is open (HID-BASIS.md §8 point 31).
* **I2C devices that do not comply** *(author, Dec 20)*. We may still want to support some
  of them. That leads either to a specific exception or to an intermediate board. Up for
  discussion.

## Revision history

| date | what changed | why |
|---|---|---|
| 2026-12-25 | Note that the unlock key is not security. *Not yet reviewed by the author* | The author asked for optional, recommended security through the whole chain, with a way back in |
| 2026-12-20 | The name of the standards is now "Assistive Device Communication Standards for Interoperability" (was "Assistive Device Communication Standards") | The author, Dec 20 |
| 2026-12-20 | Reviewed by the author. Draft number 0.2. The block stays as decided; the text now names the one default known in it, the ATSHA204A at 0x64, checked against its data sheet. A device SHOULD answer `U`. Section 10 added: the address pool, and I2C devices that do not comply. Addresses that came from memory are tagged | The author's rulings in the review |
| 2026-12-19 | The ATSHA204A added to the survey; the note on scarce addresses and the SAE J1939 idea | The author's review answers of Dec 19 |
| 2026-12-04 | The block 0x64 to 0x67, default 0x64 | Decided by the author |

A review may or may not have been sufficient. Parts that may require further review are
marked where they stand.
