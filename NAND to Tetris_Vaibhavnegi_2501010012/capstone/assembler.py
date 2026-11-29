"""Hack assembler (Nand to Tetris).  Usage: python assembler.py Prog.asm
Writes Prog.hack and (K mod 3 = 0 feature) symbols.txt with all labels
and variables and their addresses."""
import sys, os

COMP = {
 '0':'0101010','1':'0111111','-1':'0111010','D':'0001100','A':'0110000',
 '!D':'0001101','!A':'0110001','-D':'0001111','-A':'0110011',
 'D+1':'0011111','A+1':'0110111','D-1':'0001110','A-1':'0110010',
 'D+A':'0000010','D-A':'0010011','A-D':'0000111','D&A':'0000000','D|A':'0010101',
 'M':'1110000','!M':'1110001','-M':'1110011','M+1':'1110111','M-1':'1110010',
 'D+M':'1000010','D-M':'1010011','M-D':'1000111','D&M':'1000000','D|M':'1010101'}
DEST = {'':'000','M':'001','D':'010','MD':'011','A':'100','AM':'101','AD':'110','AMD':'111'}
JUMP = {'':'000','JGT':'001','JEQ':'010','JGE':'011','JLT':'100','JNE':'101','JLE':'110','JMP':'111'}

def default_symbols():
    t = {'SP':0,'LCL':1,'ARG':2,'THIS':3,'THAT':4,'SCREEN':16384,'KBD':24576}
    for i in range(16):
        t['R%d' % i] = i
    return t

def clean(line):
    return line.split('//')[0].replace(' ', '').replace('\t', '').strip()

def assemble(path):
    symbols = default_symbols()
    labels, variables = {}, {}
    lines = []                       # (line_number, text)
    with open(path) as f:
        for n, raw in enumerate(f, 1):
            s = clean(raw)
            if s:
                lines.append((n, s))

    # First reading: record labels
    pc = 0
    for n, s in lines:
        if s.startswith('('):
            name = s[1:-1]
            labels[name] = pc
            symbols[name] = pc
        else:
            pc += 1

    # Second reading: translate
    out, next_var = [], 16
    for n, s in lines:
        if s.startswith('('):
            continue
        if s[0] == '@':
            sym = s[1:]
            if sym.isdigit():
                val = int(sym)
            else:
                if sym not in symbols:
                    symbols[sym] = next_var
                    variables[sym] = next_var
                    next_var += 1
                val = symbols[sym]
            out.append(format(val, '016b'))
        else:
            dest, comp, jump = '', s, ''
            if '=' in comp:
                dest, comp = comp.split('=', 1)
            if ';' in comp:
                comp, jump = comp.split(';', 1)
            out.append('111' + COMP[comp] + DEST[dest] + JUMP[jump])

    base = os.path.splitext(path)[0]
    with open(base + '.hack', 'w') as f:
        f.write('\n'.join(out) + '\n')

    # Extra feature (K = 12, K mod 3 = 0): symbols.txt
    with open(os.path.join(os.path.dirname(os.path.abspath(path)), 'symbols.txt'), 'w') as f:
        f.write('LABELS\n')
        for k, v in labels.items():
            f.write('%s\t%d\n' % (k, v))
        f.write('VARIABLES\n')
        for k, v in variables.items():
            f.write('%s\t%d\n' % (k, v))
    return out

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python assembler.py Prog.asm')
    assemble(sys.argv[1])
