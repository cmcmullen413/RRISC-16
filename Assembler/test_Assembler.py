from Assembler import assemble

####################
# Helper Functions
####################

# Assembles and checks a single line
def assertSingleLine(asm, bin):
    # Place the asm line and bin line into lists
    asmList = [asm]
    binList = [bin]
    # Now call the assertManyLines function to check those lists
    assertManyLines(asmList, binList)

# Assembles and checks a whole list of lines
def assertManyLines(asmList, binList):
    # Assembled it into a list of binary
    assembledBin = assemble(asmList)

    # Assert the length is what is expected
    assert len(assembledBin) == len(binList)
    # Assert each line is what is expected
    for x in range(len(binList)):
        assert binList[x] == assembledBin[x]

####################
# Tests
####################

# Error Catching Tests
####################

# R-Type Tests
####################
# One test for each operation, varying registers
#
# add x0, x1, x2   -> 00 0 0 010 001 000 000
def test_add():
    assertSingleLine("add x0, x1, x2", "0000010001000000")
# sll x3, x4, x5   -> 01 0 0 101 100 011 000
def test_sll():
    assertSingleLine("sll x3, x4, x5", "0100101100011000")
# srl x6, x7, zero -> 10 0 0 000 111 110 000
def test_srl():
    assertSingleLine("srl x6, x7, zero", "1000000111110000")
# sra ra, sp, a0   -> 11 0 0 011 010 001 000
def test_sra():
    assertSingleLine("sra ra, sp, a0", "1100011010001000")
# sub a1, a2, s0   -> 00 1 0 110 101 100 000
def test_sub():
    assertSingleLine("sub a1, a2, s0", "0010110101100000")
# xor s1, x0, x1   -> 01 1 0 001 000 111 000
def test_xor():
    assertSingleLine("xor s1, x0, x1", "0110001000111000")
# or  x2, t0, t1   -> 10 1 0 100 011 010 000
def test_or():
    assertSingleLine("or x2, t0, t1",  "1010100011010000")
# and t2, x6, x7   -> 11 1 0 111 110 101 000
def test_and():
    assertSingleLine("and t2, x6, x7", "1110111110101000")

# I-Type Tests
####################
# One test for each operation, varying registers and immediates
# Immediates not only vary in value but also in dec, bin, hex, oct
#
# addi x0, x1, 0       -> 00 00000 001 000 001
def test_addi():
    assertSingleLine("addi x0, x1, 0", "0000000001000001")
# slli x2, x3, 0b01111 -> 01 01111 001 000 001
def test_slli():
    assertSingleLine("slli x2, x3, 0b01111", "0101111001000001")
# srli x4, x5, 0x1f    -> 10 11111 001 000 001
def test_srli():
    assertSingleLine("srli x4, x5, 0x1f", "1011111001000001")
# srai x6, x7, 0o25    -> 11 10101 001 000 001
def test_srai():
    assertSingleLine("srai x6, x7, 0o25", "1110101001000001")

# L-Type Tests
####################
# Test lw and jalr a few times each with varying registers and immediates
# Also test with the different base-offset formats
#
# lw x0, 0(x1)           -> 0000000 001 000 010
def test_lw_0():
    assertSingleLine("lw x0, 0(x1)", "0000000001000010")
# lw x2, 0x7f(x3)        -> 1111111 011 010 010
def test_lw_7f():
    assertSingleLine("lw x2, 0x7f(x3)", "1111111011010010")
# jalr x4, x5, 0b0111111 -> 0111111 101 100 111
def test_jalr_0111111():
    assertSingleLine("jalr x4, x5, 0b0111111", "0111111101100111")
# jalr x6, x7, 0o052     -> 0101010 111 110 111
def test_jalr_052():
    assertSingleLine("jalr x6, x7, 0o052", "0101010111110111")

# S-Type Tests
####################
# Test sw many times, varying registers and immediates
# Also test with different base-offset formats
#
# sw x1, 0x00(x0)      -> 0000 001 000 000 011
def test_sw_00():
    assertSingleLine("sw x1, 0x00(x0)", "0000001000000011")
# sw x3, -64(x2)       -> 1000 011 010 000 011
def test_sw_n64():
    assertSingleLine("sw x3, -64(x2)", "1000011010000011")
# sw x5, x4, 0b0101010 -> 0101 101 100 010 011
def test_sw_0101010():
    assertSingleLine("sw x5, x4, 0b0101010", "0101101100010011")
# sw x7, x6, 0o125     -> 1010 111 110 101 011
def test_sw_125():
    assertSingleLine("sw x7, x6, 0o125", "1010111110101011")

# SB-Type Tests
####################
# Test each branch type, varying registers and immediates
# Will be tested with labels in the multi-line tests
#
# beq x0, x1, 0o00    -> 00 00 001 000 000 101
def test_beq():
    assertSingleLine("beq x0, x1, 0o00", "0000001000000101")
# bne x2, x3, 15      -> 01 01 011 010 111 101
def test_bne():
    assertSingleLine("bne x2, x3, 15", "0101011010111101")
# blt x4, x5, 0x1f    -> 10 11 101 100 111 101
def test_blt():
    assertSingleLine("blt x4, x5, 0x1f", "1011101100111101")
# bge x6, x7, 0b10000 -> 11 10 111 110 000 101
def test_bge():
    assertSingleLine("bge x6, x7, 0b10000", "1110111110000101")

# U-Type Tests
####################
# Test lui many times, varying register and immediate
#
# lui x4, 0b00000000000 -> 00000000000 01 100
def test_lui_00000000000():
    assertSingleLine("lui x1, 0b00000000000", "0000000000001100")
# lui x5, 0x3ff         -> 01111111111 11 100
def test_lui_3ff():
    assertSingleLine("lui x3, 0x3ff", "0111111111011100")
# lui x6, 0o2000        -> 10000000000 01 100
def test_lui_2000():
    assertSingleLine("lui x5, 0o2000", "1000000000001100")
# lui x7, -1            -> 11111111111 11 100
def test_lui_n1():
    assertSingleLine("lui x7, -1", "1111111111111100")

# UJ-Type Tests
####################
# Test jal many times, varying register and immediates
# Will be tested with labels in the multi-line tests
#
# jal x0, -1           -> 111111111 000 110
def test_jal_n1():
    assertSingleLine("jal x0, -1", "111111111000110")
# jal x1, 0x000        -> 000000000 001 110
def test_jal_000():
    assertSingleLine("jal x1, 0x000", "000000000001110")
# jal x2, 0b1000000000 -> 100000000 010 110
def test_jal_1000000000():
    assertSingleLine("jal x2, 0b1000000000", "100000000010110")
# jal x3, 0o0777       -> 011111111 011 110
def test_jal_0777():
    assertSingleLine("jal x3, 0o0777", "011111111011110")

# Multi-Line Tests
####################
# Test branches and jumps with labels
#
# Procedure: add x0, x1, x2     -> 00 0 0 010 001 000 000
# jalr x4, 0(ra)                -> 0000000 001 100 111
#
# Loop:
# beq x0, x1, Break             -> 00 00 001 000 101 101
# add x2, x3, x4                -> 00 0 0 100 011 010 000
# jal x5, Procedure             -> 0000000100 101 110
# add x6, x7, x0                -> 00 0 0 000 111 110 000
# bne x1, x2, Loop              -> 01 00 010 001 100 101
# Break:
#
asmLines = [
    "Procedure: add x0, x1, x2",
    "jalr x4, 0(ra)",
    "",
    "Loop:",
    "beq x0, x1, Break",
    "add x2, x3, x4",
    "jal x5, Procedure",
    "add x6, x7, x0",
    "bne x1, x2, Loop",
    "Break:"
]
binLines = [
    "0000010001000000",
    "0000000001100111",
    "0000001000101101",
    "0000100011010000",
    "0000000100101110",
    "0000000111110000",
    "0100010001100101"
]
#
def test_labels():
    assertManyLines(asmLines, binLines)