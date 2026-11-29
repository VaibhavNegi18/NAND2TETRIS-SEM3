// Box.asm  --  K = 12
// Black box while a key is pressed, white when released.
// Start row 12, 20 rows tall, 16 px (1 word) wide.
// First word = SCREEN + 32*12 = 16384 + 384 = 16768

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE           // key pressed -> black
    @color
    M=0             // no key -> white
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1            // all 16 pixels on
(DRAW)
    @16768
    D=A
    @addr
    M=D             // addr = first word of the box
    @20
    D=A
    @n
    M=D             // n = 20 rows
(ROW)
    @color
    D=M
    @addr
    A=M
    M=D             // RAM[addr] = color
    @32
    D=A
    @addr
    M=D+M           // next row (+32 words)
    @n
    M=M-1
    D=M
    @ROW
    D;JGT           // repeat while n > 0
    @LOOP
    0;JMP
