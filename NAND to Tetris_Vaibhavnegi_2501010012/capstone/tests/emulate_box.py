"""Tiny Hack CPU emulator: checks that Box.hack draws the right box.
Usage (from the capstone folder):  python tests/emulate_box.py
Expected: black words at 16768 + 32*i for i = 0..19 while a key is down,
all zero after the key is released, and nothing else on screen changes."""
import os, sys

def run(hack, ram, steps):
    rom = [int(l, 2) for l in open(hack).read().split()]
    A = D = pc = 0
    for _ in range(steps):
        if pc >= len(rom):
            break
        i = rom[pc]
        if not i & 0x8000:
            A = i; pc += 1; continue
        y = ram[A] if i & 0x1000 else A
        c = (i >> 6) & 0x3F
        x = D
        table = {0b101010:0, 0b111111:1, 0b111010:-1, 0b001100:x, 0b110000:y,
                 0b001101:~x, 0b110001:~y, 0b001111:-x, 0b110011:-y,
                 0b011111:x+1, 0b110111:y+1, 0b001110:x-1, 0b110010:y-1,
                 0b000010:x+y, 0b010011:x-y, 0b000111:y-x, 0b000000:x&y, 0b010101:x|y}
        out = table[c]
        out = ((out + 0x8000) & 0xFFFF) - 0x8000       # signed 16-bit
        if i & 0x0008: ram[A] = out                     # M (uses old A)
        a_old = A
        if i & 0x0020: A = out & 0xFFFF
        if i & 0x0010: D = out
        j = i & 7
        jump = (j & 4 and out < 0) or (j & 2 and out == 0) or (j & 1 and out > 0)
        pc = a_old if jump else pc + 1

here = os.path.dirname(os.path.abspath(__file__))
hack = os.path.join(here, '..', 'Box.hack')
SCREEN, KBD = 16384, 24576
box = {16768 + 32 * i for i in range(20)}

ram = [0] * 24577
ram[KBD] = 65                       # key pressed
run(hack, ram, 5000)
on = {a for a in range(SCREEN, KBD) if ram[a] != 0}
ok1 = on == box and all(ram[a] == -1 for a in box)
print('Key pressed : box drawn correctly' if ok1 else 'Key pressed : WRONG', sorted(on)[:3], '...')

ram[KBD] = 0                        # key released
run(hack, ram, 5000)
ok2 = all(ram[a] == 0 for a in range(SCREEN, KBD))
print('Key released: screen cleared' if ok2 else 'Key released: WRONG')
sys.exit(0 if ok1 and ok2 else 1)
