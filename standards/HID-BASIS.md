# HID as the basis of every interface — proposal

*Part of the [Open Input Electronic Signaling Standards](../README.md).*

**Unreviewed ADHD slop / Brain Dump post AI assistant pass** (2026-12-15)

**Proposal.** Today MAPPING.md uses USB HID *usages* as the meaning of every input. This
goes one step further: a device's **USB HID report descriptor** becomes its full
description, and **every interface carries the same descriptor and the same report
bytes**. Our own wire formats (OIR, serial) become thin framings of HID reports, plus the
small 8-byte core report for hosts too small to parse HID.

Triggered by the braille display (owner, 2026-12-15: "use the USB-IF HID Braille page
(0x41) as the basis of the other interfaces … wherever possible"). The braille display's
profile under this rule is in `open_braille_display_pcb/docs/standard_text_terminal.md`.

## 1. Rules

1. **Where a HID usage exists for what the device does, use it.** Invent nothing that HID
   already names. The list of HID standards that apply to our devices is in
   [../docs/device-inventory.md](../docs/device-inventory.md) §1.
2. **One descriptor per device, built from what is fitted.** A part that is absent or
   turned off is absent from the descriptor, not present and silent.
3. **Black box.** The descriptor describes effects (actions, pointer, keys, cells,
   positions), never mechanisms (sensors, encoders, coils, segments). Mechanism detail is
   optional, in the description records (DESCRIPTOR.md §2.2), and no host may depend on it.
4. **Same bytes on every interface:**

   | interface | framing of the HID reports | ours or existing |
   |---|---|---|
   | USB | USB HID | existing |
   | Bluetooth | HID over GATT (BLE), or classic HID | existing |
   | I2C, host with an OS | HID over I2C (Microsoft; Linux `i2c-hid`); needs an interrupt line | existing |
   | I2C, small host | OIR: `H` reads the descriptor, `G` reads a report by ID, `O` writes an output report; the 8-byte core report stays | ours |
   | Serial | `H?`, `G <id>`, `O <id> <hex>`, unsolicited `R <id> <hex>` | ours |
   | 3.5 mm, XAC | none: one switch, one action | existing |

5. **The description travels as HID feature reports** on HID interfaces (vendor page,
   report IDs 0x10 core, 0x11 full, 0x12 status, proposed), and by `I` / `D` on OIR as now.
   This settles DESCRIPTOR.md §7's first open point once the vendor page is chosen.
6. **Pointer devices offer mouse or joystick.** A device with a stick or head pointer
   exposes **Mouse** (Generic Desktop 0x02) or **Joystick** (0x04), chosen by a device
   setting, and changes its descriptor (USB re-enumeration, BLE Service Changed) when the
   user changes it.
7. **Small hosts keep working.** The OIR 8-byte core report, with the eight actions and
   the pointer, remains mandatory on I2C. A Level 1 host never needs HID.

## 2. What changes in the existing documents

* **OIR-I2C.md §8:** add `H` 0x48 (+ offset: read the HID descriptor, 32-byte windows),
  `G` 0x47 (+ report ID: read a report, presses latched until read), `O` 0x4F (+ report
  ID + bytes: output report). Info block byte 5 bit 3 = "has a HID descriptor". Core
  flags bit 5 = "input reports waiting".
* **DESCRIPTOR.md §5:** HID feature report IDs and the vendor page.
* **INTERFACES.md §7 (serial):** the lines above.
* **INTERFACES.md:** a row for HID over I2C as an existing option for OS hosts.
* **MAPPING.md:** a column for the Braille page (0x41) controls, so that a braille device's
  navigation controls and the eight actions line up (Pan Left/Right ↔ LEFT/RIGHT,
  Rocker Press or Joystick Center ↔ SELECT; to decide).

## 3. Open points

1. Vendor usage page for the description feature reports.
2. Latching on `G` for state-style HID input reports: OR presses since the last read into
   the report (proposed), or keep a separate pressed-bits field.
3. HID over I2C needs an interrupt pin, which STEMMA QT / Qwiic lacks: a 5-pin or
   header option, or polling-only OIR on Qwiic.
4. Descriptor size limits: BLE Report Map 512 bytes; small hosts read in 32-byte windows.
5. Whether a device may change its descriptor at run time other than by re-enumerating.
