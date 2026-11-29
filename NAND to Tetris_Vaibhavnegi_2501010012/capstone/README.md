# Capstone Project: Make the Computer Draw a Box

**Course:** Nand to Tetris - I (ETCCNT301)
**University:** School of Engineering & Technology, K.R. Mangalam University

| | |
|---|---|
| Name | [Your full name] |
| Roll No. | 2501010012 |
| K | 12 |
| Box | starts at row 12, 20 rows tall, 16 px (1 word) wide |
| Extra assembler feature (K mod 3 = 0) | writes `symbols.txt` (labels + variables with addresses) |

## Files

| File | Purpose |
|---|---|
| `CPU.hdl`, `Memory.hdl`, `Computer.hdl` | Part A - the Hack computer |
| `assembler.py` | Part B - two-pass Hack assembler |
| `Box.asm` / `Box.hack` | Part C - box program and its machine code (made with `assembler.py`) |
| `symbols.txt` | Labels and variables of `Box.asm` |
| `make_box.py` | Generates a box program for any K |
| `tests/` | `Add.asm`, `Max.asm` with `.expected` output, and `emulate_box.py` |
| `Capstone_Project_Make_the_Computer_Draw_a_Box.docx` | Project report |

## How to run

```
python assembler.py Box.asm              # creates Box.hack and symbols.txt
python tests/emulate_box.py              # checks the box in a small Python emulator
python assembler.py tests/Add.asm        # compare tests/Add.hack with tests/Add.expected
```

Load `Box.hack` in the official CPU Emulator, enable the keyboard, and press a key to see the box.
