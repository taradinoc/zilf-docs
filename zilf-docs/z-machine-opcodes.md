[← Back to Main Index](./index.md)

# Appendix A: Other Z-Machine OP-Codes

Z-machine opcodes without direct ZIL function equivalents, used internally by the compiler to invoke routines and control the program counter.

---

### OpCALL
**Usage:** `CALL`

**Alternative Usage:** `call_vs`

**Z-Machine Version:** 3+ (call_vs)

**Assembly Syntax:** ZAPF `CALL`, Inform `call_vs`

Calls routine with 0 to 3 arguments and stores the resulting return value (the only call instruction in Version 3). Calling address 0 does nothing and returns false.

---

### OpCALL1
**Usage:** `CALL1`

**Alternative Usage:** `call_1s`

**Z-Machine Version:** 4+ (call_1s)

**Assembly Syntax:** ZAPF `CALL1`, Inform `call_1s`

Executes routine() and stores resulting return value.

---

### OpCALL2
**Usage:** `CALL2`

**Alternative Usage:** `call_2s`

**Z-Machine Version:** 4+ (call_2s)

**Assembly Syntax:** ZAPF `CALL2`, Inform `call_2s`

Executes routine(arg1) and stores resulting return value.

---

### OpICALL
**Usage:** `ICALL`

**Alternative Usage:** `call_vn`

**Z-Machine Version:** 5+ (call_vn)

**Assembly Syntax:** ZAPF `ICALL`, Inform `call_vn`

Like CALL, calls routine with 0 to 3 arguments and discards the result.

---

### OpICALL1
**Usage:** `ICALL1`

**Alternative Usage:** `call_1n`

**Z-Machine Version:** 5+ (call_1n)

**Assembly Syntax:** ZAPF `ICALL1`, Inform `call_1n`

Executes routine() and discards the result.

---

### OpICALL2
**Usage:** `ICALL2`

**Alternative Usage:** `call_2n`

**Z-Machine Version:** 5+ (call_2n)

**Assembly Syntax:** ZAPF `ICALL2`, Inform `call_2n`

Executes routine(arg1) and discards the result.

---

### OpIXCALL
**Usage:** `IXCALL`

**Alternative Usage:** `call_vn2`

**Z-Machine Version:** 5+ (call_vn2)

**Assembly Syntax:** ZAPF `IXCALL`, Inform `call_vn2`

Calls routine with a variable number (0 to 7) of arguments using an extra operand-type byte, discarding the result.

---

### OpJUMP
**Usage:** `JUMP`

**Alternative Usage:** `jump`

**Z-Machine Version:** 1+ (jump)

**Assembly Syntax:** ZAPF `JUMP`, Inform `jump`

Unconditional jump to a given label using a 2-byte signed offset applied to the program counter.

---

### OpNOOP
**Usage:** `NOOP`

**Alternative Usage:** `nop`

**Z-Machine Version:** 1+ (nop)

**Assembly Syntax:** ZAPF `NOOP`, Inform `nop`

No-operation instruction (never emitted in Infocom story files; likely originally intended as a breakpoint).

---

### OpXCALL
**Usage:** `XCALL`

**Alternative Usage:** `call_vs2`

**Z-Machine Version:** 4+ (call_vs2)

**Assembly Syntax:** ZAPF `XCALL`, Inform `call_vs2`

Like IXCALL, calls routine with 0 to 7 arguments and stores the resulting return value.

---