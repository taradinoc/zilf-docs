[← Back to Main Index](./index.md)

# Appendix B: Z-Machine Header Fields

Z-machine ordinary and extended header field-spec symbols used with LOWCORE and LOWCORE-TABLE.

---

## Ordinary Header Fields
*Standard 64-byte Z-machine header fields (bytes 0-55) accessible via LOWCORE and LOWCORE-TABLE.*

### HdrCHRSET
**Usage:** `CHRSET`

**Z-Machine Version:** Versions 5+

**Header Offset:** `52-53` | **Access Mode:** `R`

Bytes 52-53 (Ver 5-, R): Alphabet table byte address, or 0 for default ZSCII alphabet.

---

### HdrCLRWRD
**Usage:** `CLRWRD`

**Z-Machine Version:** Versions 5+

**Header Offset:** `44-45` | **Access Mode:** `R`

Bytes 44-45 (Ver 5-, R): Default background color (byte 44) and default foreground color (byte 45).

---

### HdrCRCNT
**Usage:** `CRCNT`

**Z-Machine Version:** Version 5 only

**Header Offset:** `48-49` | **Access Mode:** `R/W`

Bytes 48-49 (Ver 5, R/W): Version 5 header field at bytes 48-49.

---

### HdrCRFUNC
**Usage:** `CRFUNC`

**Alternative Usage:** `STDREV`

**Z-Machine Version:** All versions (1+)

**Header Offset:** `50-51` | **Access Mode:** `R/W`

Bytes 50-51 (Ver 1-, R/W): Standard revision number.

---

### HdrENDLOD
**Usage:** `ENDLOD`

**Z-Machine Version:** All versions (1+)

**Header Offset:** `4-5` | **Access Mode:** `R`

Bytes 4-5 (Ver 1-, R): Base of high memory (byte address).

---

### HdrEXTAB
**Usage:** `EXTAB`

**Z-Machine Version:** Versions 5+

**Header Offset:** `54-55` | **Access Mode:** `R`

Bytes 54-55 (Ver 5-, R): Header extension table byte address.

**See Also:** [`LOWCORE`](./z-code-built-ins.md#lowcore)

---

### HdrFLAGS
**Usage:** `FLAGS`

**Z-Machine Version:** 1- (bit 0), 3- (bit 1), 5- (bits 3-7), 6- (bits 2, 8)

**Header Offset:** `16-17` | **Access Mode:** `R/W`

Bytes 16-17 (Flags 2, R/W): Bit 0 transcripting (V1-, R/W), Bit 1 force monospace (V3-, R/W), Bit 2 redraw request (V6-, R/W), Bit 3 pictures (V5-, R), Bit 4 UNDO (V5-, R; V3 Lurking Horror sound), Bit 5 mouse (V5-, R), Bit 6 colors (V5-, R), Bit 7 sound (V5-, R), Bit 8 menu (V6, R).

**See Also:** [`LOWCORE`](./z-code-built-ins.md#lowcore)

---

### HdrFWORDS
**Usage:** `FWORDS`

**Z-Machine Version:** Versions 2+

**Header Offset:** `24-25` | **Access Mode:** `R`

Bytes 24-25 (Ver 2-, R): Byte address of the abbreviations (frequent words) table.

---

### HdrFWRD
**Usage:** `FWRD`

**Z-Machine Version:** 5 (byte 38 width, byte 39 height), 6- (byte 38 height, byte 39 width)

**Header Offset:** `38-39` | **Access Mode:** `R`

Bytes 38-39 (Ver 5-, R): Font width and height in units (V5: byte 38 width, byte 39 height; V6+: byte 38 height, byte 39 width).

---

### HdrGLOBALS
**Usage:** `GLOBALS`

**Z-Machine Version:** All versions (1+)

**Header Offset:** `12-13` | **Access Mode:** `R`

Bytes 12-13 (Ver 1-, R): Byte address of the global variables table.

---

### HdrHWRD
**Usage:** `HWRD`

**Z-Machine Version:** Versions 5+

**Header Offset:** `34-35` | **Access Mode:** `R`

Bytes 34-35 (Ver 5-, R): Screen width in units.

---

### HdrINTID
**Usage:** `INTID`

**Z-Machine Version:** Versions 4+

**Header Offset:** `30` | **Access Mode:** `R`

Byte 30 (Ver 4-, R): Interpreter number.

---

### HdrINTVER
**Usage:** `INTVER`

**Z-Machine Version:** Versions 4+

**Header Offset:** `31` | **Access Mode:** `R`

Byte 31 (Ver 4-, R): Interpreter version.

---

### HdrINTWRD
**Usage:** `INTWRD`

**Z-Machine Version:** Versions 4+

**Header Offset:** `30-31` | **Access Mode:** `R`

Bytes 30-31 (Ver 4-, R): Interpreter number and version word.

---

### HdrLMRG
**Usage:** `LMRG`

**Alternative Usage:** `FOFF`

**Z-Machine Version:** Versions 5+

**Header Offset:** `40-41` | **Access Mode:** `R`

Bytes 40-41 (Ver 5-, R): Routines offset divided by 8.

---

### HdrOBJECT
**Usage:** `OBJECT`

**Z-Machine Version:** All versions (1+)

**Header Offset:** `10-11` | **Access Mode:** `R`

Bytes 10-11 (Ver 1-, R): Byte address of the object table.

---

### HdrPCHKSUM
**Usage:** `PCHKSUM`

**Z-Machine Version:** Versions 3+

**Header Offset:** `28-29` | **Access Mode:** `R`

Bytes 28-29 (Ver 3-, R): File checksum verified by VERIFY.

---

### HdrPLENTH
**Usage:** `PLENTH`

**Z-Machine Version:** Versions 3+

**Header Offset:** `26-27` | **Access Mode:** `R`

Bytes 26-27 (Ver 3-, R): Length of story file (scaled by version).

---

### HdrPURBOT
**Usage:** `PURBOT`

**Z-Machine Version:** All versions (1+)

**Header Offset:** `14-15` | **Access Mode:** `R`

Bytes 14-15 (Ver 1-, R): Base of static memory (byte address).

---

### HdrRMRG
**Usage:** `RMRG`

**Alternative Usage:** `SOFF`

**Z-Machine Version:** Versions 5+

**Header Offset:** `42-43` | **Access Mode:** `R`

Bytes 42-43 (Ver 5-, R): Static strings offset divided by 8.

---

### HdrSCRH
**Usage:** `SCRH`

**Z-Machine Version:** Versions 4+

**Header Offset:** `33` | **Access Mode:** `R`

Byte 33 (Ver 4-, R): Screen width in characters.

---

### HdrSCRV
**Usage:** `SCRV`

**Z-Machine Version:** Versions 4+

**Header Offset:** `32` | **Access Mode:** `R`

Byte 32 (Ver 4-, R): Screen height in lines (255 = infinite).

---

### HdrSCRWRD
**Usage:** `SCRWRD`

**Z-Machine Version:** Versions 4+

**Header Offset:** `32-33` | **Access Mode:** `R`

Bytes 32-33 (Ver 4-, R): Screen height and width word.

---

### HdrSERI1
**Usage:** `SERI1`

**Z-Machine Version:** Versions 3+

**Header Offset:** `20-21` | **Access Mode:** `R`

Bytes 20-21 (Ver 3-, R): Serial number MM-part.

---

### HdrSERI2
**Usage:** `SERI2`

**Z-Machine Version:** Versions 3+

**Header Offset:** `22-23` | **Access Mode:** `R`

Bytes 22-23 (Ver 3-, R): Serial number DD-part.

---

### HdrSERIAL
**Usage:** `SERIAL`

**Z-Machine Version:** Versions 3+

**Header Offset:** `18-19` | **Access Mode:** `R`

Bytes 18-19 (Ver 3-, R): Serial number YY-part (start of 6-byte ASCII serial number).

**See Also:** [`LOWCORE-TABLE`](./z-code-built-ins.md#lowcore-table)

---

### HdrSTART
**Usage:** `START`

**Z-Machine Version:** 1-5 (PC byte addr), 6 (main routine packed addr)

**Header Offset:** `6-7` | **Access Mode:** `R`

Bytes 6-7 (Ver 1-5/6, R): Initial program counter byte address (V1-5) or packed address of initial main routine (V6).

---

### HdrTCHARS
**Usage:** `TCHARS`

**Z-Machine Version:** Versions 5+

**Header Offset:** `46-47` | **Access Mode:** `R`

Bytes 46-47 (Ver 5-, R): Byte address of terminating characters table.

---

### HdrTWID
**Usage:** `TWID`

**Z-Machine Version:** Versions 6+

**Header Offset:** `48-49` | **Access Mode:** `R`

Bytes 48-49 (Ver 6-, R): Total width in pixels of text sent to output stream 3.

---

### HdrVOCAB
**Usage:** `VOCAB`

**Z-Machine Version:** All versions (1+)

**Header Offset:** `8-9` | **Access Mode:** `R`

Bytes 8-9 (Ver 1-, R): Byte address of the dictionary (vocabulary table).

---

### HdrVWRD
**Usage:** `VWRD`

**Z-Machine Version:** Versions 5+

**Header Offset:** `36-37` | **Access Mode:** `R`

Bytes 36-37 (Ver 5-, R): Screen height in units.

---

### HdrZORKID
**Usage:** `ZORKID`

**Alternative Usage:** `RELEASEID`

**Z-Machine Version:** All versions (1+)

**Header Offset:** `2-3` | **Access Mode:** `R`

Bytes 2-3 (Ver 1-, R): Release number word (traditionally 11 bits masked with *3777* in Infocom games).

**See Also:** [`LOWCORE`](./z-code-built-ins.md#lowcore)

---

### HdrZVERSION
**Usage:** `ZVERSION`

**Z-Machine Version:** 1-3 (V1-3 Flags 1), 4- (V4+ Flags 1)

**Header Offset:** `0-1` | **Access Mode:** `R`

Bytes 0-1 (Ver 1-, R): Byte 0 is the Z-machine version number; Byte 1 is Flags 1 (V1-3: status line type, split disc, Tandy bit, status line unavailable, screen-splitting, proportional font; V4+: colors, pictures, bold, italic, monospace, sound, timed input).

**See Also:** [`LOWCORE`](./z-code-built-ins.md#lowcore)

---

## Extended Header Fields
*Header extension table fields (Version 5+, pointed to by EXTAB) accessible via LOWCORE.*

### HdrBSTAT
**Usage:** `BSTAT`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:20-21` | **Access Mode:** `R/W`

Extended header bytes 20-21 (Ver 5-, R/W): Extended header button status field.

---

### HdrBUTTON
**Usage:** `BUTTON`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:16-17` | **Access Mode:** `R/W`

Extended header bytes 16-17 (Ver 5-, R/W): Extended header button state field.

---

### HdrJOYSTICK
**Usage:** `JOYSTICK`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:18-19` | **Access Mode:** `R/W`

Extended header bytes 18-19 (Ver 5-, R/W): Extended header joystick field.

---

### HdrJSTAT
**Usage:** `JSTAT`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:22-23` | **Access Mode:** `R/W`

Extended header bytes 22-23 (Ver 5-, R/W): Extended header joystick status field.

---

### HdrMSEDIR
**Usage:** `MSEDIR`

**Alternative Usage:** `FLAGS3`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:8-9` | **Access Mode:** `R/W`

Extended header bytes 8-9 (Ver 5-, R/W): Flags 3 (Bit 0: game wants to use transparency).

---

### HdrMSEINV
**Usage:** `MSEINV`

**Alternative Usage:** `TRUFGC`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:10-11` | **Access Mode:** `R/W`

Extended header bytes 10-11 (Ver 5-, R/W): True default foreground colour.

---

### HdrMSETBL
**Usage:** `MSETBL`

**Alternative Usage:** `UNITBL`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:6-7` | **Access Mode:** `R/W`

Extended header bytes 6-7 (Ver 5-, R/W): Unicode translation table address (optional).

---

### HdrMSEVRB
**Usage:** `MSEVRB`

**Alternative Usage:** `TRUBGC`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:12-13` | **Access Mode:** `R/W`

Extended header bytes 12-13 (Ver 5-, R/W): True default background colour.

---

### HdrMSEWRD
**Usage:** `MSEWRD`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:14-15` | **Access Mode:** `R/W`

Extended header bytes 14-15 (Ver 5-, R/W): Extended header mouse word.

---

### HdrMSLOCX
**Usage:** `MSLOCX`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:2-3` | **Access Mode:** `R`

Extended header bytes 2-3 (Ver 5-, R): X-coordinate of mouse after a click.

---

### HdrMSLOCY
**Usage:** `MSLOCY`

**Z-Machine Version:** Versions 5+

**Header Offset:** `ext:4-5` | **Access Mode:** `R`

Extended header bytes 4-5 (Ver 5-, R): Y-coordinate of mouse after a click.

---