"""Generates Box.asm for a given K, so the box can be moved or resized quickly.
Usage: python make_box.py [K]        (default K = 12)
Start row = K, height = 20 rows, width = 16 * ((K mod 4) + 1) pixels."""
import sys

K = int(sys.argv[1]) if len(sys.argv) > 1 else 12
words = (K % 4) + 1            # box width in 16-pixel words
first = 16384 + 32 * K         # SCREEN + 32*row

asm = f"""// Box.asm  --  K = {K}
// Start row {K}, 20 rows tall, {16 * words} px ({words} word(s)) wide.
// First word = SCREEN + 32*{K} = {first}

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE
    @color
    M=0
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1
(DRAW)
    @{first}
    D=A
    @rowaddr
    M=D             // start of current row
    @20
    D=A
    @rows
    M=D
(ROW)
    @rowaddr
    D=M
    @addr
    M=D             // addr = first word of this row
    @{words}
    D=A
    @cols
    M=D
(COL)
    @color
    D=M
    @addr
    A=M
    M=D             // RAM[addr] = color
    @addr
    M=M+1
    @cols
    M=M-1
    D=M
    @COL
    D;JGT
    @32
    D=A
    @rowaddr
    M=D+M           // next row
    @rows
    M=M-1
    D=M
    @ROW
    D;JGT
    @LOOP
    0;JMP
"""
open('Box_generated.asm', 'w').write(asm)
print(f'Box_generated.asm written: K={K}, start word {first}, width {16*words}px')
