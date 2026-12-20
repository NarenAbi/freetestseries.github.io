# Generates the four chapter-wise tests of Digital Processors and Communication:
#   data/tnpsc-ae-proc-ch1.js … ch4.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit IX — 8085, 8086 and 8051 architecture, instruction sets and
#   assembly language programming; memory and I/O interfacing with 8255, 8253, 8279 and 8257; ARM and PIC basics;
#   classification of signals, DFT properties, FFT, FIR and IIR (Butterworth, Chebyshev) filters;
#   PCM, adaptive delta modulation, FDM and TDM, network topologies and the 7-layer OSI model.
# New questions in the exam's style (short theory + instruction-tracing + easy calculator-free numericals + figure questions),
# no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-proc-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))


# ============================================================ Chapter 1
chapter(1, "8085 & 8086 Microprocessors: Architecture, Instructions & Programming",
        "the architecture of the 8085 and 8086, registers, buses, timing, interrupts, addressing modes, the instruction set and simple assembly language programs")

Q("In the 8086 system shown, DS = 3000H and the offset in BX = 0250H. The 20-bit physical address of the memory operand is",
  "30250H", "32500H", "03250H", "3250H",
  "Physical address = segment × 10H + offset.\n"
  "= 30000H + 0250H = ==30250H==.\n"
  "Multiplying by 10H simply adds one hex zero to the segment value.\n"
  "• PA = Segment × 16 + Offset\n• Each segment can be up to 64 KB long", fig="c1_seg")

Q("During a machine cycle of the 8085 the status signals have the levels shown. The machine cycle is a",
  "memory write cycle", "memory read cycle", "I/O write cycle", "opcode fetch cycle",
  "IO/M̅ = 0 means memory (not I/O). S_{1} S_{0} = 0 1 means a write.\n"
  "So it is a ==memory write cycle==.\n"
  "• IO/M̅ = 0, S_{1}S_{0} = 11 → opcode fetch; 10 → memory read; 01 → memory write\n• IO/M̅ = 1 → I/O read (10) or I/O write (01)", fig="c1_status")

Q("The stack of an 8085 holds the data shown, with SP = 2050H. After the instruction POP H is executed, the contents of H, L and SP are",
  "H = 3CH, L = 1AH, SP = 2052H", "H = 1AH, L = 3CH, SP = 2052H", "H = 3CH, L = 1AH, SP = 204EH", "H = 77H, L = 1AH, SP = 2048H",
  "POP H copies the byte at SP into L and the byte at SP + 1 into H, then adds 2 to SP.\n"
  "L ← (2050H) = 1AH, H ← (2051H) = 3CH, SP = 2050H + 2.\n"
  "Answer: ==H = 3CH, L = 1AH, SP = 2052H==.\n"
  "• POP: lower register first, then SP + 2\n• PUSH: SP − 2; higher register is stored at the higher address", fig="c1_stack")

Q("Of the 8085 interrupts shown, the one that is ONLY edge-triggered (a rising edge sets an internal flip-flop) is",
  "RST 7.5", "TRAP", "RST 6.5", "INTR",
  "==RST 7.5== responds to a rising edge, which is latched in an internal flip-flop until it is served.\n"
  "TRAP is both edge- and level-triggered; RST 6.5, RST 5.5 and INTR are level-triggered.\n"
  "• Priority: TRAP > RST 7.5 > RST 6.5 > RST 5.5 > INTR\n• RST 7.5 → edge; RST 6.5, 5.5, INTR → level; TRAP → edge + level", fig="c1_intr")

Q("The 8085 can perform 16-bit operations by using its registers in pairs. The valid register pairs are",
  "BC, DE and HL", "AB, CD and EH", "BC, DE and SP only", "AF, BC and DH",
  "The six general-purpose registers form ==three pairs: BC, DE and HL==.\n"
  "HL is also used as a memory pointer (M).\n"
  "• B–C, D–E, H–L pairs; A + flags = PSW\n• SP and PC are separate 16-bit registers")

Q("Which of the following 8085 instructions is a three-byte instruction?",
  "LDA 2050H", "MOV A, B", "MVI A, 2FH", "ADD M",
  "LDA needs one opcode byte and a two-byte (16-bit) address, so ==LDA 2050H== is a three-byte instruction.\n"
  "MOV A, B and ADD M are one byte; MVI A, 2FH is two bytes.\n"
  "• 1 byte: register/implied; 2 bytes: 8-bit data or port\n• 3 bytes: 16-bit data or address (LXI, LDA, STA, JMP, CALL)")

Q("After the 8085 instruction LXI H, 4580H is executed, the registers H and L contain",
  "H = 45H, L = 80H", "H = 80H, L = 45H", "H = 45H, L = 45H", "H = 00H, L = 80H",
  "LXI loads the 16-bit number into the pair: the high byte goes to H and the low byte to L.\n"
  "So ==H = 45H, L = 80H==.\n"
  "• In memory the instruction is stored as 21H, 80H, 45H (low byte first)\n• Low byte → L (or C, E), high byte → H (or B, D)")

Q("In an 8085, HL = 2345H and DE = 6789H. After the instruction XCHG, the contents of HL and DE are",
  "HL = 6789H, DE = 2345H", "HL = 2345H, DE = 6789H", "HL = 6789H, DE = 6789H", "HL = 4523H, DE = 8967H",
  "XCHG exchanges H with D and L with E.\n"
  "So ==HL = 6789H, DE = 2345H==. No flags are affected.\n"
  "• XCHG: HL ↔ DE\n• XTHL: HL ↔ top of stack; SPHL: SP ← HL")

Q("In an 8085, A = 9AH and B = 76H. After ADD B is executed, the accumulator and the carry flag are",
  "A = 10H, CY = 1", "A = 110H, CY = 0", "A = 10H, CY = 0", "A = EFH, CY = 1",
  "9AH + 76H = 110H. Only 8 bits stay in A, so A = 10H and the ninth bit goes to the carry.\n"
  "Answer: ==A = 10H, CY = 1==.\n"
  "• Sum > FFH → CY = 1\n• A = 10H is non-zero, so Z = 0")

Q("In an 8085, A = 25H and B = 40H. After the instruction CMP B, the carry and zero flags are",
  "CY = 1, Z = 0", "CY = 0, Z = 1", "CY = 0, Z = 0", "CY = 1, Z = 1",
  "CMP B works out A − B without changing A. Since A < B, a borrow occurs: CY = 1. The result is not zero: Z = 0.\n"
  "Answer: ==CY = 1, Z = 0==.\n"
  "• A < B → CY = 1\n• A = B → Z = 1\n• A > B → CY = 0 and Z = 0")

Q("The 8085 instruction ORA A is often used in programs because it",
  "clears the carry flag and sets S, Z and P according to A, without changing A",
  "clears the accumulator to zero",
  "sets every bit of the accumulator to 1",
  "complements the accumulator",
  "A OR A = A, so the accumulator does not change. Logical instructions reset CY, so ORA A ==clears the carry flag and updates S, Z and P for the value in A==.\n"
  "• XRA A → clears A and CY\n• ORA A / ANA A → test A without changing it")

Q("The 8085 instructions STC and then CMC are executed one after the other. The carry flag is finally",
  "0", "1", "unchanged from its old value", "equal to the zero flag",
  "STC sets CY = 1. CMC complements CY, so CY becomes ==0==.\n"
  "• STC → CY = 1\n• CMC → CY = complement of CY\n• There is no 'clear carry' instruction in the 8085")

Q("In an 8085, HL = 1234H. After the instruction DAD H, the HL pair contains",
  "2468H", "1234H", "3412H", "0000H",
  "DAD H adds HL to itself: 1234H + 1234H = ==2468H==. This doubles the number in HL.\n"
  "DAD changes only the carry flag.\n"
  "• DAD rp: HL ← HL + rp\n• DAD H = shift HL left by one bit")

Q("An 8085 executes the delay loop below. The total number of T-states taken is\n"
  "MVI B, 03H (7 T)\nLOOP: DCR B (4 T)\nJNZ LOOP (10 T if it jumps, 7 T if not)",
  "46", "42", "49", "36",
  "MVI runs once: 7 T.\n"
  "DCR runs 3 times: 3 × 4 = 12 T.\n"
  "JNZ jumps twice (10 T each) and falls through once (7 T): 20 + 7 = 27 T.\n"
  "Total = 7 + 12 + 27 = ==46 T-states==.\n"
  "• Delay = total T-states × clock period\n• The last JNZ does not jump, so it takes fewer T-states")

Q("In memory-mapped I/O of the 8085, the I/O devices are accessed by using",
  "memory-reference instructions such as LDA, STA and MOV M with 16-bit addresses",
  "only the IN and OUT instructions with 8-bit port addresses",
  "only the RIM and SIM instructions",
  "the serial lines SID and SOD",
  "In memory-mapped I/O the device is given a memory address, so ==memory instructions with 16-bit addresses== are used.\n"
  "Up to 64 K addresses are shared between memory and I/O.\n"
  "• Memory-mapped: 16-bit address, any memory instruction\n• I/O-mapped: 8-bit port, only IN/OUT, IO/M̅ = 1")

Q("The 8085 instruction that copies the contents of the HL pair into the stack pointer is",
  "SPHL", "XTHL", "PCHL", "SHLD",
  "==SPHL== loads SP with HL.\n"
  "PCHL loads PC with HL (a jump); XTHL exchanges HL with the top of the stack; SHLD stores HL in memory.\n"
  "• SPHL → SP ← HL\n• PCHL → PC ← HL")

Q("The 8085 instruction RIM is used to",
  "read the interrupt masks, pending interrupts and the serial input bit into the accumulator",
  "reset all the interrupts",
  "enable the INTR interrupt",
  "send a bit out on the SOD line",
  "RIM (Read Interrupt Mask) ==loads the accumulator with the interrupt masks, the pending interrupts, the IE flag and the SID bit==.\n"
  "SIM is the instruction that sets the masks and sends data out on SOD.\n"
  "• RIM → read masks + SID\n• SIM → set masks + SOD\n• EI / DI → enable / disable all maskable interrupts")

Q("The addressing mode of the 8085 instruction STAX B is",
  "register indirect addressing", "direct addressing", "immediate addressing", "implied addressing",
  "STAX B stores A at the memory address held in the BC pair. The register pair points to memory, so it is ==register indirect addressing==.\n"
  "• STAX / LDAX use BC or DE as pointers\n• MOV M and MVI M use HL as the pointer")

Q("When the 8085 executes IN 80H, the port address 80H appears on",
  "both the lower (AD_{7}–AD_{0}) and the upper (A_{15}–A_{8}) halves of the address bus",
  "the lower half of the address bus only",
  "the upper half of the address bus only",
  "the data bus only, during T_{1}",
  "For IN and OUT the 8-bit port address is ==copied on both A_{15}–A_{8} and AD_{7}–AD_{0}==, so either half can be decoded.\n"
  "• I/O-mapped I/O → 256 input and 256 output ports\n• IO/M̅ = 1 during the I/O read/write cycle")

Q("The 8086 is divided into a bus interface unit (BIU) and an execution unit (EU). The ALU, the general-purpose registers and the flag register are in the",
  "execution unit", "bus interface unit", "instruction queue", "segment registers",
  "The ==EU== decodes and executes instructions, so it holds the ALU, the general registers (AX, BX, CX, DX, SP, BP, SI, DI) and the flags.\n"
  "The BIU holds the segment registers, IP, the address adder and the 6-byte queue.\n"
  "• BIU → fetches instructions, forms addresses\n• EU → decodes and executes")

Q("The maximum size of one memory segment in the 8086 is",
  "64 KB", "1 MB", "16 KB", "256 bytes",
  "The offset is a 16-bit number, so one segment can span 2^{16} = ==64 KB==.\n"
  "Four segments (CS, DS, SS, ES) can be active at a time within the 1 MB space.\n"
  "• Segment size → 64 KB (16-bit offset)\n• Segments start on 16-byte boundaries")

Q("In an 8086 system, DS = 1000H. Memory locations 12000H and 12001H hold 34H and 12H. After MOV AX, [2000H], the register AX contains",
  "1234H", "3412H", "0034H", "2000H",
  "PA = 10000H + 2000H = 12000H. The 8086 stores words 'low byte first' (little-endian).\n"
  "AL ← 34H from 12000H, AH ← 12H from 12001H, so AX = ==1234H==.\n"
  "• Little-endian: lower byte at the lower address\n• PA = DS × 10H + offset")

Q("The flags that are present in the 8086 but NOT in the 8085 are",
  "overflow, direction, interrupt and trap flags", "carry, zero and sign flags",
  "auxiliary carry and parity flags", "zero and parity flags only",
  "The 8086 keeps the five 8085 flags and adds ==OF, DF, IF and TF== — nine flags in all.\n"
  "• Status flags: CF, PF, AF, ZF, SF, OF\n• Control flags: TF, IF, DF")

Q("When the 8086 works in maximum mode, the bus control signals are generated by the",
  "8288 bus controller", "8284 clock generator", "8259 interrupt controller", "8255 PPI",
  "In maximum mode the status lines S̅_{2}–S̅_{0} go to the ==8288 bus controller==, which produces the memory and I/O control signals.\n"
  "• Minimum mode → single processor, the 8086 makes its own control signals\n• Maximum mode → multiprocessor, the 8288 makes them")

Q("In the 8086 instruction IN AL, DX, the port address is",
  "held in the DX register, so up to 65,536 ports can be addressed",
  "fixed as an 8-bit number in the instruction",
  "taken from the DS register",
  "always 00H",
  "This is variable-port addressing: ==DX holds a 16-bit port address==, giving up to 64 K ports.\n"
  "With a fixed port (IN AL, 80H) only 256 ports can be used.\n"
  "• Fixed port → 8-bit, in the instruction\n• Variable port → 16-bit, in DX")

Q("The 8086 instruction XLAT replaces AL with a byte taken from a look-up table. The table's starting address is held in",
  "BX", "SI", "CX", "BP",
  "XLAT adds AL to ==BX== (table base in DS) and copies that byte into AL: AL ← [BX + AL].\n"
  "It is used for code conversion, for example binary to seven-segment codes.\n"
  "• XLAT: AL ← DS:[BX + AL]\n• Table length up to 256 bytes")

Q("In an 8086 system the signals BHE̅ and A_{0} are both 0 during a memory cycle. The processor is transferring",
  "a 16-bit word on D_{15}–D_{0}", "a byte on D_{7}–D_{0} only",
  "a byte on D_{15}–D_{8} only", "no data (idle)",
  "BHE̅ = 0 enables the high bank (odd addresses) and A_{0} = 0 enables the low bank (even addresses). Both banks are active, so ==a whole word is moved==.\n"
  "• BHE̅ A_{0} = 00 → word; 01 → high byte; 10 → low byte; 11 → none\n• A word at an even address takes one bus cycle")

Q("In an 8086, AX = 0064H (100 in decimal) and BL = 08H. After DIV BL, the registers AL and AH contain",
  "AL = 0CH (quotient), AH = 04H (remainder)", "AL = 04H, AH = 0CH",
  "AL = 0DH, AH = 00H", "AL = 0CH, AH = 00H",
  "8-bit division: AX ÷ BL. 100 ÷ 8 = 12 remainder 4.\n"
  "Quotient goes to AL and remainder to AH: ==AL = 0CH, AH = 04H==.\n"
  "• Byte DIV: AL = quotient, AH = remainder\n• Word DIV: DX:AX ÷ src → AX = quotient, DX = remainder")

Q("The 8085 instruction LXI H, 2050H needs",
  "3 machine cycles and 10 T-states", "2 machine cycles and 7 T-states",
  "1 machine cycle and 4 T-states", "4 machine cycles and 13 T-states",
  "LXI H, 2050H = opcode fetch (4 T) + two memory reads for the two data bytes (3 T + 3 T).\n"
  "So it takes ==3 machine cycles and 10 T-states==.\n"
  "• Opcode fetch 4 T; memory read/write 3 T\n• Each extra byte → one more memory read")
Q("The 8085 software instruction RST 3 transfers control to the memory address",
  "0018H", "0003H", "0030H", "0024H",
  "For RST n the vector address is n × 8.\n"
  "3 × 8 = 24 = ==0018H==.\n"
  "• RST 0 → 0000H … RST 7 → 0038H\n• Hardware vectors: TRAP 0024H, RST 5.5 002CH, 6.5 0034H, 7.5 003CH")


# ============================================================ Chapter 2
chapter(2, "8051 Microcontroller, ARM & PIC and Peripheral Interfacing",
        "the 8051 microcontroller, ARM and PIC basics, memory and I/O interfacing and the 8255 PPI, 8253 timer, 8279 keyboard/display and 8257 DMA controllers")

Q("Memory chips of 8 KB are selected by a 3-to-8 decoder driven by A_{15}, A_{14} and A_{13}, as shown. The address range of the chip connected to output Y_{2} is",
  "4000H – 5FFFH", "2000H – 3FFFH", "6000H – 7FFFH", "0200H – 03FFH",
  "Y_{2} is active when A_{15} A_{14} A_{13} = 0 1 0.\n"
  "Lowest address: 010 0000 0000 0000 = 4000H. Highest: 010 1 1111 1111 1111 = 5FFFH.\n"
  "Range: ==4000H – 5FFFH== (8 KB).\n"
  "• Each decoder output selects one 8 KB block: Y_{n} starts at n × 2000H\n• A_{12}–A_{0} (13 lines) select a location inside the chip", fig="c2_dec")

Q("The control word shown is written into the control register of an 8255. The ports are now set as",
  "Port A, Port B and Port C all input ports in mode 0", "all three ports as output ports in mode 0",
  "Port A in mode 2 and Port B in mode 1", "the bit set/reset mode for Port C",
  "10011011 = 9BH. D7 = 1 → I/O mode. D6 D5 = 00 → Port A mode 0; D4 = 1 → Port A input; D3 = 1 → Port C upper input; D2 = 0 → Port B mode 0; D1 = 1 → Port B input; D0 = 1 → Port C lower input.\n"
  "So ==all ports are inputs in mode 0==.\n"
  "• 1 = input, 0 = output in the I/O control word\n• 80H → all outputs; 9BH → all inputs (mode 0)", fig="c2_cw")

Q("A counter of the 8253 is loaded with N = 5 and gives the output shown: a low pulse one clock period wide after every 5 clock pulses, repeating continuously. The counter is working in",
  "mode 2 (rate generator)", "mode 3 (square-wave generator)", "mode 0 (interrupt on terminal count)", "mode 4 (software-triggered strobe)",
  "A repeating low pulse, one clock wide, once every N clocks is the ==rate generator (mode 2)== — a divide-by-N counter.\n"
  "Mode 3 would give a square wave (about half the period high, half low).\n"
  "• Mode 2 → one narrow pulse every N clocks\n• Mode 3 → square wave of period N clocks", fig="c2_8253")

Q("The internal data RAM map of the 8051 is shown. The area X (20H – 2FH) is the",
  "bit-addressable area, giving 128 individually addressable bits", "special function register area",
  "stack area fixed by hardware", "external program memory",
  "The 16 bytes from 20H to 2FH form the ==bit-addressable area==: 16 × 8 = 128 bits with bit addresses 00H to 7FH.\n"
  "• 00H–1FH: four register banks\n• 20H–2FH: bit-addressable\n• 30H–7FH: scratch-pad RAM\n• 80H–FFH: SFRs", fig="c2_ram")

Q("In the 8051, bit 0 of RAM byte 20H has the bit address 00H. The bit address of bit 7 of RAM byte 21H is",
  "0FH", "17H", "21H", "08H",
  "Each byte holds 8 bits. Byte 20H → bits 00H–07H; byte 21H → bits 08H–0FH.\n"
  "Bit 7 of byte 21H = 08H + 7 = ==0FH==.\n"
  "• Bit address = (byte − 20H) × 8 + bit number\n• SETB 0FH sets that single bit")

Q("When the 8051 is reset, the program counter and the stack pointer contain",
  "PC = 0000H and SP = 07H", "PC = 0000H and SP = 00H", "PC = FFFFH and SP = 07H", "PC = 0030H and SP = 30H",
  "After reset ==PC = 0000H (program starts there) and SP = 07H==, so the first PUSH goes to 08H (register bank 1 area).\n"
  "Programs usually move SP to 30H or above.\n"
  "• Reset: PC = 0000H, SP = 07H, ports = FFH\n• The stack grows upwards in the 8051")

Q("The 8051 instruction used to call a subroutine located anywhere in the 64 KB program memory is",
  "LCALL", "ACALL", "SJMP", "RETI",
  "==LCALL== carries a full 16-bit address, so it can reach anywhere in 64 KB.\n"
  "ACALL has an 11-bit address and reaches only within the same 2 KB page.\n"
  "• LCALL/LJMP → 3 bytes, 64 KB range\n• ACALL/AJMP → 2 bytes, 2 KB page")

Q("In the 8051, after MOV A, #25H and then SWAP A, the accumulator contains",
  "52H", "25H", "DAH", "4AH",
  "SWAP A exchanges the upper and lower nibbles: 2 | 5 → 5 | 2.\n"
  "So A = ==52H==.\n"
  "• SWAP A = rotate A by 4 bits\n• Useful for packing and unpacking BCD digits")

Q("In the 8051, the operating modes of Timer 0 and Timer 1 are selected by the special function register",
  "TMOD", "TCON", "SCON", "PCON",
  "==TMOD== holds the mode bits (M1, M0), C/T̅ and GATE for both timers.\n"
  "TCON holds the run bits (TR0, TR1) and overflow flags (TF0, TF1).\n"
  "• TMOD → mode select; TCON → start/stop and flags\n• SCON → serial port; PCON → power control and SMOD")

Q("Serial port mode 1 of the 8051 is",
  "an 8-bit UART with a variable baud rate set by Timer 1", "a shift register with a fixed baud rate of f/12",
  "a 9-bit UART with a fixed baud rate", "a parallel port mode",
  "Mode 1 sends 10 bits per frame (start + 8 data + stop) as ==an 8-bit UART whose baud rate is set by Timer 1==.\n"
  "• Mode 0: shift register; Mode 1: 8-bit UART, variable\n• Mode 2: 9-bit UART, fixed; Mode 3: 9-bit UART, variable")

Q("Among the interrupts of the 8051, the one with the highest priority by default (when all have the same priority level) is",
  "external interrupt 0 (INT0)", "the serial port interrupt", "Timer 1 overflow", "external interrupt 1 (INT1)",
  "The default polling order is INT0 → TF0 → INT1 → TF1 → serial. So ==INT0== is served first.\n"
  "The order can be changed with the IP register.\n"
  "• Vector addresses: INT0 0003H, TF0 000BH, INT1 0013H, TF1 001BH, serial 0023H\n• IE enables, IP sets high priority")

Q("An 8051 runs with a 12 MHz crystal. One machine cycle of the standard 8051 takes",
  "1 μs", "12 μs", "83 ns", "0.5 μs",
  "One machine cycle = 12 oscillator periods.\n"
  "12 × (1/12 MHz) = ==1 μs==.\n"
  "• Machine cycle = 12 / f_{osc}\n• With 11.0592 MHz, one machine cycle ≈ 1.085 μs")

Q("The EA̅ pin of the 8051 is connected to ground. The microcontroller will then",
  "fetch the program only from external program memory", "fetch the program only from internal ROM",
  "disable all interrupts", "stop the oscillator",
  "EA̅ = 0 tells the 8051 to ==fetch all code from external memory==, starting at 0000H.\n"
  "EA̅ = 1 (V_{CC}) uses the internal ROM first.\n"
  "• EA̅ = 0 → external code only\n• PSEN̅ strobes external program memory")

Q("In the 8051, the accumulator holds C7H. After ANL A, #0FH is executed, the accumulator contains",
  "07H", "C0H", "CFH", "C8H",
  "AND with 0FH keeps the lower nibble and clears the upper nibble.\n"
  "C7H AND 0FH = ==07H==.\n"
  "• ANL with 0 → clears bits (masking)\n• ORL with 1 → sets bits; XRL with 1 → complements bits")

Q("Mode 1 of the 8255 is",
  "strobed (handshake) input/output for Port A and Port B, with Port C lines giving the handshake signals",
  "simple input/output with no handshake",
  "bidirectional transfer on Port A only",
  "the bit set/reset mode",
  "Mode 1 = ==strobed I/O==. Port A and Port B transfer data, and Port C lines supply STB̅, IBF, OBF̅, ACK̅ and INTR.\n"
  "• Mode 0 → simple I/O\n• Mode 1 → handshake I/O (Ports A, B)\n• Mode 2 → bidirectional (Port A only)")

Q("The control word needed to RESET bit PC2 of the 8255 using the bit set/reset (BSR) mode is",
  "04H", "05H", "0AH", "84H",
  "BSR word: D7 = 0, D6–D4 = 000, D3 D2 D1 = bit number (2 = 010), D0 = 0 for reset.\n"
  "0000 0100 = ==04H==.\n"
  "• D0 = 1 → set, D0 = 0 → reset\n• Set PC2 would be 05H")

Q("In an 8255, the address lines A_{1} A_{0} = 0 1 select",
  "Port B", "Port A", "Port C", "the control register",
  "A_{1} A_{0}: 00 → Port A, ==01 → Port B==, 10 → Port C, 11 → control register.\n"
  "• Four addresses for one 8255\n• The control register can only be written, not read")

Q("Counter 0 of an 8253 is fed with a 2.4 MHz clock and used in mode 3 to give a 1 kHz square wave. The count to be loaded is",
  "2400", "240", "1200", "4800",
  "Count = clock frequency ÷ output frequency = 2.4 MHz ÷ 1 kHz = ==2400==.\n"
  "• N = f_{clk} / f_{out}\n• Load the count as low byte first, then high byte (when RL = 11)")

Q("The largest count that a counter of the 8253 can hold in binary mode is obtained by loading 0000H. It gives a division ratio of",
  "65,536", "65,535", "9999", "256",
  "The 16-bit down-counter wraps from 0000H to FFFFH, so loading 0000H gives the maximum of 2^{16} = ==65,536== counts.\n"
  "In BCD mode the maximum is 10^{4} = 10,000.\n"
  "• Binary → max 65,536\n• BCD → max 10,000")

Q("Mode 4 of the 8253 programmable interval timer is the",
  "software-triggered strobe", "hardware-triggered strobe", "rate generator", "square-wave generator",
  "In mode 4 the output stays high and gives a single low pulse (strobe) one clock wide when the count, started by writing it (software), reaches zero. So it is the ==software-triggered strobe==.\n"
  "• Mode 0 interrupt on TC; Mode 1 one-shot; Mode 2 rate generator\n• Mode 3 square wave; Mode 4 software strobe; Mode 5 hardware strobe")

Q("In the decoded scan mode of the 8279, the four scan lines are decoded internally, so the number of display digits it can drive is",
  "4", "8", "16", "2",
  "In decoded mode only one scan line is low at a time, so the four lines select at most ==4 digits== (and 4 keyboard rows).\n"
  "In encoded mode, an external decoder gives up to 16 digits.\n"
  "• Decoded → 4 digits\n• Encoded → up to 16 digits with an external decoder")

Q("In the N-key rollover mode of the 8279,",
  "every key pressed is recognised and its code is entered in the FIFO, even if other keys are held down",
  "only the first key is accepted while others are pressed",
  "no key code is stored until all keys are released",
  "the display is blanked while a key is pressed",
  "N-key rollover treats each key on its own: ==every key pressed is debounced and its code goes into the FIFO in the order of pressing==.\n"
  "In 2-key lockout, a second key pressed together with the first is ignored.\n"
  "• 2-key lockout → safe, one key at a time\n• N-key rollover → fast typing")

Q("In each 16-bit terminal count register of the 8257, the lower 14 bits hold the byte count. The two upper bits (D15 and D14) specify",
  "the type of DMA operation: read, write or verify", "the channel priority", "the clock frequency", "the address of the peripheral",
  "D15 D14 give the ==type of DMA cycle==: 01 → DMA write, 10 → DMA read, 00 → verify.\n"
  "• Lower 14 bits → (number of bytes − 1)\n• Max block per channel = 16 KB")

Q("To transfer a block of 1024 bytes through channel 0 of the 8257, the lower 14 bits of its terminal count register are loaded with",
  "1023 (03FFH)", "1024 (0400H)", "1025 (0401H)", "0000H",
  "The 8257 counts down to zero and the last byte is moved when the count is 0, so it is loaded with N − 1.\n"
  "1024 − 1 = ==1023 = 03FFH==.\n"
  "• TC value = number of bytes − 1\n• The TC pin goes high on the last byte")

Q("In an ARM processor, register R14 is used as the",
  "link register, holding the return address of a subroutine", "program counter", "stack pointer", "status register",
  "A BL (branch with link) instruction saves the return address in ==R14, the link register==.\n"
  "• R13 → stack pointer\n• R14 → link register\n• R15 → program counter; CPSR → status flags")

Q("Most ARM instructions can be executed conditionally because",
  "every instruction has a 4-bit condition field checked against the CPSR flags",
  "the ARM has a separate conditional coprocessor",
  "all instructions are 16-bit Thumb instructions",
  "the ARM has no flags at all",
  "Each 32-bit ARM instruction carries ==a 4-bit condition field (EQ, NE, GT, …)==, so it runs only if the flags match. This reduces branches.\n"
  "• Condition codes use N, Z, C, V in the CPSR\n• Fewer branches → better pipeline use")

Q("In a PIC microcontroller, a bit of the TRIS register is set to 1. The corresponding port pin then works as",
  "an input", "an output", "an analog comparator only", "a clock pin",
  "TRIS sets the direction of each pin: ==1 = input, 0 = output== (easy to remember: 1 looks like 'I', 0 looks like 'O').\n"
  "• TRISB = FFH → all of Port B input\n• TRISB = 00H → all of Port B output")

Q("The PIC16F series of microcontrollers uses program-memory instruction words that are",
  "14 bits wide", "8 bits wide", "16 bits wide", "32 bits wide",
  "PIC16F (mid-range) instructions are ==14 bits wide== while the data bus is 8 bits. This is possible because of the Harvard architecture (separate buses).\n"
  "• PIC10/12 → 12-bit; PIC16 → 14-bit; PIC18 → 16-bit instructions\n• About 35 instructions in the mid-range set")

Q("An 8 K × 8 memory chip is mapped so that its first address is 2000H. Its last address is",
  "3FFFH", "2FFFH", "27FFH", "4000H",
  "8 K = 8192 = 2000H locations. Last address = 2000H + 2000H − 1 = ==3FFFH==.\n"
  "• Last address = first address + size − 1\n• 8 K needs 13 address lines (A12–A0)")

Q("In partial (incomplete) address decoding, some address lines are not used in the decoding. The result is that",
  "each memory or I/O location responds to more than one address (fold-back or aliasing)",
  "the memory becomes faster",
  "no chip select signal is needed",
  "the memory capacity doubles",
  "Unused address lines can be 0 or 1, so ==the same location appears at several addresses (fold-back)==.\n"
  "It saves decoding hardware but wastes address space.\n"
  "• Absolute decoding → one unique address per location\n• Partial decoding → cheaper, but aliasing")


# ============================================================ Chapter 3
chapter(3, "Signals, DFT, FFT & Digital Filters (FIR and IIR)",
        "classification of signals and systems, properties of the DFT, FFT computation, FIR filters and IIR filters with Butterworth and Chebyshev approximations")

Q("The sequence x(n) = {1, 2, 1, 0} is shown. The value X(1) of its 4-point DFT is",
  "−j2", "j2", "2", "4",
  "For N = 4, W = e^{−jπ/2} = −j, so X(1) = Σ x(n)(−j)^{n}.\n"
  "= 1(1) + 2(−j) + 1(−1) + 0(j) = 1 − j2 − 1 = ==−j2==.\n"
  "• 4-point DFT factors for k = 1: 1, −j, −1, j\n• X(0) = sum of samples = 4", fig="c3_seq")

Q("The radix-2 decimation-in-time butterfly shown has inputs a = 5 and b = 3 with twiddle factor W^{0} = 1. The outputs A and B are",
  "A = 8, B = 2", "A = 2, B = 8", "A = 15, B = 5", "A = 8, B = −2",
  "Butterfly: A = a + W b, B = a − W b.\n"
  "A = 5 + 3 = 8, B = 5 − 3 = 2. Answer: ==A = 8, B = 2==.\n"
  "• One butterfly = 1 complex multiplication + 2 complex additions\n• N-point FFT has (N/2) log_{2}N butterflies", fig="c3_bfly")

Q("A digital filter has the pole-zero plot shown: poles at z = ±j0.5 and a zero at z = −0.8. Its transfer function has the form H(z) = K(1 + 0.8z^{−1}) / D(z), where D(z) is",
  "1 + 0.25z^{−2}", "1 − 0.25z^{−2}", "1 + 0.5z^{−1}", "1 + 0.5z^{−2}",
  "Poles at ±j0.5: (z − j0.5)(z + j0.5) = z^{2} + 0.25.\n"
  "Dividing by z^{2}: D(z) = ==1 + 0.25z^{−2}==. Both poles have |z| = 0.5 < 1, so the filter is stable.\n"
  "• (z − jp)(z + jp) = z^{2} + p^{2}\n• Stable when all poles lie inside the unit circle", fig="c3_pz")
Q("The window function w(n) shown, used for FIR filter design, is the",
  "triangular (Bartlett) window", "rectangular window", "Hamming window", "Kaiser window",
  "w(n) rises linearly to 1 at the centre and falls linearly to 0 at both ends — this is the ==triangular (Bartlett) window==.\n"
  "• Rectangular → all ones; Hanning/Hamming → raised cosine shapes\n• Smoother windows → lower side lobes, wider main lobe", fig="c3_win")

Q("The signal x(t) = e^{−2t} u(t) is",
  "an energy signal with energy 1/4", "a power signal with power 1/4",
  "an energy signal with energy 1/2", "neither an energy nor a power signal",
  "E = ∫_{0}^{∞} e^{−4t} dt = 1/4. The energy is finite, so the power is zero.\n"
  "It is ==an energy signal with E = 1/4==.\n"
  "• Finite energy, zero power → energy signal (decaying pulses)\n• Finite power, infinite energy → power signal (periodic signals)")

Q("A signal that can be described completely at every instant by a mathematical formula is called a",
  "deterministic signal", "random signal", "noise signal", "aperiodic random signal",
  "If its value at every time is known exactly from an expression, it is a ==deterministic signal==.\n"
  "A random signal can only be described by probability (for example noise).\n"
  "• Deterministic → sin ωt, e^{−at}\n• Random → thermal noise, speech as seen by a receiver")

Q("The discrete-time signal x(n) = cos(2n) is",
  "not periodic, because 2/(2π) is not a ratio of integers", "periodic with period π",
  "periodic with period 2", "periodic with period 1",
  "x(n) = cos(ω_{0}n) is periodic only if ω_{0}/2π = k/N is rational.\n"
  "Here ω_{0}/2π = 1/π, which is irrational, so cos(2n) is ==not periodic==.\n"
  "• cos(ω_{0}t) is always periodic in continuous time\n• In discrete time, ω_{0}/2π must be rational")

Q("The discrete-time system y(n) = x(n) · x(n − 1) is",
  "non-linear", "linear", "non-causal", "time-variant",
  "Doubling the input makes the output four times larger, so superposition fails: the system is ==non-linear==.\n"
  "It is causal (uses present and past inputs) and time-invariant.\n"
  "• Products or powers of the input → non-linear\n• Test linearity with a·x_{1} + b·x_{2}")
Q("The system y(n) = x(n) + x(n + 1) is",
  "non-causal, because the output depends on a future input", "causal and recursive",
  "causal, because it uses only two samples", "non-linear",
  "y(n) needs x(n + 1), a future value, so the system is ==non-causal==.\n"
  "• Causal → output depends only on present and past inputs\n• Real-time filters must be causal")

Q("The 4-point DFT of the sequence x(n) = δ(n − 1) = {0, 1, 0, 0} is",
  "{1, −j, −1, j}", "{1, 1, 1, 1}", "{1, j, −1, −j}", "{0, 1, 0, 0}",
  "X(k) = W_{4}^{k} = (−j)^{k} for k = 0, 1, 2, 3.\n"
  "So X(k) = ==1, −j, −1, j==. A delay gives a linear phase factor; the magnitude stays 1.\n"
  "• δ(n) → all ones\n• δ(n − m) → W_{N}^{km}")

Q("The N-point DFT of a sequence that is real and even (circularly symmetric) is",
  "real and even", "imaginary and odd", "complex and odd", "real and odd",
  "For a real, even sequence the sine terms cancel, so its DFT is ==real and even==.\n"
  "• Real and even → real and even\n• Real and odd → imaginary and odd")

Q("For an N-point DFT, X(k + N) is equal to",
  "X(k)", "−X(k)", "X*(k)", "X(N − k)",
  "W_{N}^{(k+N)n} = W_{N}^{kn}, so the DFT repeats every N points: ==X(k + N) = X(k)== (periodicity).\n"
  "• Both x(n) and X(k) are treated as periodic with period N\n• This is why DFT shifts are circular")

Q("Zero-padding a sequence before computing its DFT",
  "gives more closely spaced samples of the same spectrum but does not improve the true frequency resolution",
  "removes aliasing from the signal",
  "increases the energy of the signal",
  "reduces the number of computations",
  "Adding zeros increases N, so the DFT samples the same DTFT at ==closer spacing==. True resolution depends on the length of real data.\n"
  "• Zero-padding also brings N up to a power of 2 for the FFT\n• Bin spacing = f_{s}/N")

Q("The twiddle factor W_{8}^{2}, where W_{N} = e^{−j2π/N}, equals",
  "−j", "j", "−1", "1",
  "W_{8}^{2} = e^{−j2π(2)/8} = e^{−jπ/2} = cos 90° − j sin 90° = ==−j==.\n"
  "• W_{8}^{0} = 1, W_{8}^{2} = −j, W_{8}^{4} = −1, W_{8}^{6} = j\n• W_{N}^{N} = 1")

Q("The symmetry property of the twiddle factor used to save computations in the FFT is",
  "W_{N}^{k + N/2} = −W_{N}^{k}", "W_{N}^{k + N/2} = W_{N}^{k}", "W_{N}^{k + N} = −W_{N}^{k}", "W_{N}^{2k} = W_{N}^{k}",
  "W_{N}^{N/2} = e^{−jπ} = −1, so ==W_{N}^{k + N/2} = −W_{N}^{k}==. One multiplication serves both outputs of a butterfly.\n"
  "• Symmetry: W^{k+N/2} = −W^{k}\n• Periodicity: W^{k+N} = W^{k}")

Q("The total number of butterflies in a 16-point radix-2 FFT is",
  "32", "16", "64", "8",
  "Stages = log_{2}16 = 4, butterflies per stage = N/2 = 8.\n"
  "Total = 4 × 8 = ==32==.\n"
  "• Butterflies = (N/2) log_{2}N\n• Complex multiplications ≤ (N/2) log_{2}N")

Q("In the decimation-in-frequency (DIF) radix-2 FFT algorithm,",
  "the input is in natural order and the output is in bit-reversed order",
  "the input is in bit-reversed order and the output is in natural order",
  "both input and output are in bit-reversed order",
  "no bit reversal is ever needed",
  "DIF splits the output (frequency) samples into even and odd groups, so ==the input is in natural order and the output comes out bit-reversed==.\n"
  "DIT is the opposite.\n"
  "• DIT: input bit-reversed, output natural\n• DIF: input natural, output bit-reversed")

Q("For a 16-point transform, direct DFT computation needs N^{2} complex multiplications, while the radix-2 FFT needs (N/2) log_{2}N. The FFT is faster by a factor of",
  "8", "4", "16", "2",
  "Direct DFT: 16^{2} = 256. FFT: 8 × 4 = 32.\n"
  "Speed-up = 256 / 32 = ==8==.\n"
  "• Speed-up = 2N / log_{2}N\n• The gain grows quickly as N increases")

Q("The FIR filter y(n) = x(n) − x(n − 1) is a",
  "high-pass filter", "low-pass filter", "band-stop filter", "all-pass filter",
  "H(e^{jω}) = 1 − e^{−jω}. At ω = 0, H = 0; at ω = π, H = 2.\n"
  "It blocks DC and passes high frequencies: a ==high-pass filter== (first difference).\n"
  "• Sum of neighbours → low-pass\n• Difference of neighbours → high-pass")

Q("An FIR filter has an impulse response of length 11 (11 coefficients). In its direct-form realisation, the number of delay elements needed is",
  "10", "11", "12", "5",
  "A length-N FIR filter needs N − 1 delays: 11 − 1 = ==10==.\n"
  "It also needs 11 multipliers and 10 adders.\n"
  "• Length N → order N − 1 → N − 1 delays\n• Linear-phase symmetry can halve the multipliers")

Q("Which of the following is NOT a method of designing FIR filters?",
  "Bilinear transformation", "Windowing (Fourier series) method", "Frequency sampling method", "Optimal equiripple (Parks–McClellan) method",
  "The ==bilinear transformation== converts an analog filter into an IIR digital filter.\n"
  "FIR design uses windowing, frequency sampling or optimal methods.\n"
  "• IIR design: impulse invariance, bilinear transformation\n• FIR design: windows, frequency sampling, Parks–McClellan")

Q("In FIR filter design, the rectangular window has a peak side-lobe level of about",
  "−13 dB", "−31 dB", "−41 dB", "−57 dB",
  "The rectangular window has the highest side lobes, about ==−13 dB==, which cause large ripples (Gibbs effect).\n"
  "• Rectangular −13 dB, Hanning −31 dB, Hamming −41 dB, Blackman −57 dB\n• Lower side lobes → wider main lobe")

Q("In the impulse invariance method, an analog pole at s = −a is mapped to a digital pole at",
  "z = e^{−aT}", "z = −aT", "z = 1 − aT", "z = e^{aT}",
  "Sampling e^{−at} at t = nT gives (e^{−aT})^{n}, whose z-transform has a pole at ==z = e^{−aT}== (T = sampling period).\n"
  "• Since |e^{−aT}| < 1 for a > 0, stable analog → stable digital\n• Mapping z = e^{sT} causes aliasing")

Q("Pre-warping of the critical frequencies is done in the bilinear transformation method in order to",
  "compensate for the non-linear frequency warping between Ω and ω", "remove aliasing",
  "make the filter FIR", "reduce the filter order to one",
  "The mapping Ω = (2/T) tan(ω/2) compresses the frequency axis non-linearly. Pre-warping the band edges first ==makes the digital filter's edges land at the required frequencies==.\n"
  "• Warping is the price paid for no aliasing\n• Pre-warp: Ω = (2/T) tan(ω/2)")

Q("At the cut-off frequency Ω = Ω_{c}, the magnitude of a Butterworth low-pass filter of ANY order N is",
  "1/√2 (−3 dB)", "1/2 (−6 dB)", "1 (0 dB)", "1/N",
  "|H(jΩ)| = 1/√(1 + (Ω/Ω_{c})^{2N}). At Ω = Ω_{c}: 1/√(1 + 1) = ==1/√2 = −3 dB==, whatever N is.\n"
  "• All Butterworth curves pass through −3 dB at Ω_{c}\n• Higher N → sharper fall after Ω_{c}")

Q("A Butterworth low-pass filter must give at least 40 dB attenuation at Ω = 10 Ω_{c}. The minimum order needed is",
  "2", "1", "3", "4",
  "Far into the stop band, attenuation ≈ 20N dB per decade. 10 Ω_{c} is one decade above Ω_{c}.\n"
  "20N ≥ 40 → N = ==2==.\n"
  "• Roll-off = 20N dB/decade = 6N dB/octave\n• Higher order → steeper roll-off")

Q("The poles of an analog Butterworth low-pass filter lie",
  "on a circle of radius Ω_{c}, equally spaced in angle", "on an ellipse", "on the imaginary axis",
  "at the origin only",
  "The 2N roots of 1 + (s/jΩ_{c})^{2N} = 0 lie ==on a circle of radius Ω_{c}, equally spaced==. The left-half-plane poles form the stable filter.\n"
  "• Butterworth → circle\n• Chebyshev → ellipse")

Q("A type-I Chebyshev filter has a ripple parameter ε = 1. The pass-band ripple is",
  "3 dB", "1 dB", "0.5 dB", "6 dB",
  "The pass band swings between 1 and 1/√(1 + ε^{2}) = 1/√2.\n"
  "Ripple = 20 log √2 = ==3 dB==.\n"
  "• Ripple (dB) = 10 log(1 + ε^{2})\n• Smaller ε → smaller ripple")

Q("Compared with an FIR filter meeting the same magnitude specifications, an IIR filter usually",
  "needs far fewer coefficients but does not have linear phase", "always has exactly linear phase",
  "is always stable whatever its coefficients", "cannot be realised recursively",
  "Feedback lets an IIR filter meet sharp specifications with ==a low order (few coefficients), but its phase is non-linear== and it can become unstable.\n"
  "• IIR → efficient, non-linear phase, needs a stability check\n• FIR → linear phase, always stable, higher order")

Q("The direct form II realisation of an IIR filter is called a canonic structure because it",
  "uses the minimum number of delay elements", "has no multipliers",
  "is always free of quantisation errors", "needs no adders",
  "Direct form II shares one delay line between the feedback and feed-forward parts, so it uses ==the minimum number of delays==, equal to the filter order.\n"
  "• Direct form I → 2N delays\n• Direct form II → N delays (canonic)")


# ============================================================ Chapter 4
chapter(4, "Digital Communication: PCM, Delta Modulation, FDM/TDM, Topologies & OSI",
        "sampling, pulse code modulation and demodulation, delta and adaptive delta modulation, FDM and TDM, data communication network topologies and the 7-layer OSI model")

Q("A 3-bit uniform quantiser with a step size of 1 V covers 0 to 8 V, as shown. A sample of 5.4 V is applied. The code word sent and the quantised value are",
  "101 and 5.5 V", "110 and 6 V", "101 and 5 V", "100 and 4.5 V",
  "5.4 V lies in the interval 5 V – 6 V, which is interval number 5 = binary 101.\n"
  "The level used is the middle of the interval, 5.5 V. Answer: ==101 and 5.5 V==.\n"
  "• Quantisation error here = 5.5 − 5.4 = 0.1 V (always ≤ Δ/2)\n• 3 bits → 8 levels", fig="c4_quant")

Q("The staircase approximation produced by a delta modulator over seven sampling instants T1 to T7 is shown. The transmitted bit sequence is",
  "1 1 1 0 1 0 0", "1 1 0 1 0 1 1", "1 1 1 1 0 0 0", "0 0 0 1 0 1 1",
  "A step up is sent as 1 and a step down as 0.\n"
  "Up, up, up, down, up, down, down → ==1 1 1 0 1 0 0==.\n"
  "• Delta modulation sends 1 bit per sample\n• The receiver rebuilds the staircase with an integrator", fig="c4_dm")

Q("The network shown connects six nodes. The topology and the number of links used are",
  "ring topology with 6 links", "mesh topology with 15 links", "star topology with 6 links", "bus topology with 1 link",
  "Each node is joined to exactly two neighbours, closing a loop: a ==ring with 6 links== (one link per node).\n"
  "In a simple ring, a break in any link can stop the whole network unless a dual ring is used.\n"
  "• Ring → n links; Star → n links to a hub\n• Full mesh → n(n − 1)/2 links", fig="c4_ring")

Q("In the OSI model shown, the layer marked X and its data unit (PDU) are",
  "transport layer, segment", "network layer, packet", "data link layer, frame", "session layer, bit",
  "Counting from the bottom, layer 4 is the ==transport layer==, whose data unit is the ==segment==.\n"
  "• PDUs: L1 bit, L2 frame, L3 packet, L4 segment, L5–L7 data/message\n• Transport → end-to-end delivery and port numbers", fig="c4_osi")

Q("A signal band-limited to 5 kHz is sampled at 8 kHz. The result is that",
  "aliasing occurs, because the sampling rate is below the Nyquist rate of 10 kHz",
  "the signal is recovered perfectly",
  "the bandwidth doubles but no distortion occurs",
  "only quantisation noise increases",
  "The Nyquist rate is 2 × 5 = 10 kHz. Sampling at 8 kHz is too slow, so the spectra overlap: ==aliasing==.\n"
  "An anti-aliasing low-pass filter is used before the sampler.\n"
  "• f_{s} ≥ 2 f_{m} to avoid aliasing\n• Anti-aliasing filter → limits f_{m} before sampling")

Q("A speech signal is sampled at 8 kHz and each sample is coded into 7 bits. The bit rate of the PCM signal is",
  "56 kbps", "64 kbps", "15 kbps", "112 kbps",
  "Bit rate = n × f_{s} = 7 × 8000 = ==56 kbps==.\n"
  "• R_{b} = n f_{s}\n• Minimum bandwidth = R_{b}/2")

Q("A PCM quantiser has 256 levels. The number of bits used per sample is",
  "8", "7", "16", "256",
  "Levels L = 2^{n}. 256 = 2^{8}, so n = ==8 bits==.\n"
  "• n = log_{2} L\n• 128 levels → 7 bits; 1024 levels → 10 bits")

Q("In a PCM system the number of bits per sample is increased from 8 to 10, with the sampling rate unchanged. The required transmission bandwidth",
  "increases by 25 %", "decreases by 25 %", "doubles", "stays the same",
  "Bandwidth ∝ bit rate = n f_{s}. Going from 8 to 10 bits, 10/8 = 1.25, so it ==increases by 25 %==.\n"
  "In return, the SQNR improves by about 12 dB (6 dB per bit).\n"
  "• PCM trades bandwidth for noise performance\n• Each extra bit → about +6 dB SQNR")

Q("A uniform 4-bit quantiser handles input signals from −5 V to +5 V. The step size is",
  "0.625 V", "1.25 V", "0.3125 V", "2.5 V",
  "Levels = 2^{4} = 16. Step size Δ = range / levels = 10/16 = ==0.625 V==.\n"
  "Maximum quantisation error = Δ/2 ≈ 0.31 V.\n"
  "• Δ = (V_{max} − V_{min}) / 2^{n}\n• Error lies between −Δ/2 and +Δ/2")

Q("The μ-law companding used in PCM systems of North America and Japan uses μ equal to",
  "255", "87.6", "100", "8",
  "μ-law uses ==μ = 255==; A-law (Europe, India) uses A = 87.6.\n"
  "Companding compresses large signals at the transmitter and expands them at the receiver.\n"
  "• μ-law → 255 (North America, Japan)\n• A-law → 87.6 (Europe, India)")

Q("The correct order of operations in a PCM receiver is",
  "regeneration → decoding → reconstruction (low-pass) filtering",
  "decoding → sampling → quantising",
  "quantising → encoding → regeneration",
  "reconstruction filtering → regeneration → decoding",
  "The receiver first ==regenerates== the noisy pulses, then ==decodes== the code words into sample values, and finally ==filters== them to rebuild the analog signal.\n"
  "• Transmitter: sample → quantise → encode\n• Receiver: regenerate → decode → low-pass filter")

Q("The two sources of noise in a PCM system are",
  "quantisation noise and channel (bit-error) noise", "slope overload and granular noise",
  "thermal noise and shot noise only", "flicker noise and partition noise",
  "PCM output is affected by ==quantisation noise== (from rounding) and ==channel noise== that causes bit errors.\n"
  "With good repeaters, quantisation noise usually dominates.\n"
  "• Slope overload and granular noise belong to delta modulation\n• More bits → less quantisation noise")

Q("Differential PCM (DPCM) transmits",
  "the coded difference between the present sample and its predicted value",
  "every sample coded with a fixed 8 bits",
  "only the sign of each sample",
  "the analog signal without sampling",
  "Neighbouring samples are similar, so DPCM sends ==the difference between the sample and a prediction==. Fewer bits are needed than in PCM.\n"
  "• DPCM → lower bit rate than PCM for the same quality\n• Delta modulation = 1-bit DPCM")

Q("The number of bits sent per sample in a delta modulation system is",
  "1", "2", "8", "depends on the step size",
  "Delta modulation sends ==1 bit per sample==: 1 for step up and 0 for step down.\n"
  "So the bit rate equals the sampling rate, which must be much higher than the Nyquist rate.\n"
  "• Bit rate = f_{s} in DM\n• Simple hardware: comparator + integrator")

Q("Granular (idle) noise in delta modulation becomes large when",
  "the step size is too large for a slowly varying or nearly constant signal",
  "the step size is too small for a fast-rising signal",
  "the sampling rate is very high",
  "the signal has a large slope",
  "For a nearly flat signal the staircase keeps hunting up and down by one step. ==A large step size makes this hunting (granular noise) large==.\n"
  "• Large Δ → granular noise\n• Small Δ → slope overload\n• ADM adapts Δ to balance both")

Q("In adaptive delta modulation, when several successive output bits are the same (all 1s or all 0s), the step size is",
  "increased", "decreased", "kept constant", "made zero",
  "Repeated bits mean the staircase is falling behind a steep signal, so the step size is ==increased== to avoid slope overload. When bits alternate, it is decreased to reduce granular noise.\n"
  "• Same bits → bigger step\n• Alternating bits → smaller step")

Q("In an adaptive delta modulation system, the receiver can follow the changes in step size because",
  "it uses the same step-size rule on the received bit pattern, so no extra information is sent",
  "the transmitter sends the step size separately",
  "the step size is fixed at the receiver",
  "a pilot carrier is sent with the signal",
  "The step size depends only on past bits, which the receiver also has. ==Applying the same rule, it rebuilds the same step sizes== with no extra data.\n"
  "• ADM keeps the 1-bit simplicity of DM\n• It gives better quality than DM at the same bit rate")

Q("Four signals, each sampled at 10 kHz and coded into 8 bits, are time-division multiplexed (no synchronisation bits). The line bit rate is",
  "320 kbps", "80 kbps", "40 kbps", "160 kbps",
  "Bit rate = channels × bits × f_{s} = 4 × 8 × 10 kHz = ==320 kbps==.\n"
  "• Frame = one sample from every channel\n• Frame rate = sampling rate")

Q("In the T1 (24-channel) TDM-PCM system, each frame carries 24 channels of 8 bits plus one framing bit. The number of bits in one frame is",
  "193", "192", "200", "256",
  "Bits per frame = 24 × 8 + 1 = ==193==.\n"
  "At 8000 frames per second this gives 1.544 Mbps.\n"
  "• Frame period = 1/8000 = 125 μs\n• E1 (India): 32 slots × 8 = 256 bits per frame")

Q("Guard bands are left between adjacent channels in frequency division multiplexing mainly to",
  "avoid interference (crosstalk) between neighbouring channels", "increase the channel bandwidth",
  "carry the synchronisation pulses", "reduce the sampling rate",
  "Practical filters are not sharp, so a small gap — the ==guard band== — keeps one channel's spectrum from spilling into the next.\n"
  "• Total FDM bandwidth = sum of channel bandwidths + guard bands\n• TDM uses guard times instead")

Q("Five voice channels, each 3 kHz wide, are frequency division multiplexed with a 1 kHz guard band between adjacent channels. The minimum bandwidth needed is",
  "19 kHz", "20 kHz", "15 kHz", "24 kHz",
  "Five channels need 4 guard bands between them.\n"
  "BW = 5 × 3 + 4 × 1 = 15 + 4 = ==19 kHz==.\n"
  "• n channels → (n − 1) guard bands\n• Guard bands are only between channels")

Q("Crosstalk between channels in an FDM system is mainly caused by",
  "non-linearities in the system and imperfect band-pass filters", "slow sampling",
  "wrong frame synchronisation", "too many bits per sample",
  "Non-linear amplifiers create intermodulation products and filters let some energy leak, so ==non-linearity and imperfect filtering== cause FDM crosstalk.\n"
  "• FDM → crosstalk from non-linearity\n• TDM → crosstalk from pulse spreading (inadequate bandwidth)")

Q("A line configuration in which more than two devices share one communication link is called a",
  "multipoint (multidrop) connection", "point-to-point connection", "full-mesh connection", "simplex connection",
  "When several devices share a single link it is a ==multipoint (multidrop) connection==. A dedicated link between just two devices is point-to-point.\n"
  "• Bus networks are multipoint\n• Mesh and star links are point-to-point")
Q("In a star topology of 10 computers connected to a central hub, the number of cables needed is",
  "10", "45", "9", "20",
  "Each computer has its own cable to the hub, so ==10 cables== are needed.\n"
  "If one cable fails only that computer is cut off; if the hub fails, all are cut off.\n"
  "• Star → n links\n• Mesh → n(n − 1)/2 links")

Q("A full mesh network connects 5 devices. The total number of I/O ports needed in all the devices together is",
  "20", "10", "5", "25",
  "Each device needs n − 1 = 4 ports. Total = 5 × 4 = ==20 ports== (and 10 links, since each link uses 2 ports).\n"
  "• Ports per device = n − 1\n• Links = n(n − 1)/2")

Q("The physical layer of the OSI model is concerned with",
  "transmitting raw bits: voltage levels, bit timing, connectors and the transmission medium",
  "routing of packets", "encryption of data", "dialogue control between applications",
  "The physical layer ==sends raw bits== and defines signal levels, bit rate, cables and connectors.\n"
  "• Hubs and repeaters work at layer 1\n• Data link adds framing and MAC addresses")

Q("The MAC (hardware) address of a network card is used at the OSI",
  "data link layer", "network layer", "transport layer", "physical layer",
  "MAC addresses identify devices on the same link, so they belong to the ==data link layer== (layer 2). IP addresses are used at the network layer.\n"
  "• Layer 2 → MAC address, frames, switches\n• Layer 3 → IP address, packets, routers")

Q("Protocols such as HTTP, FTP and SMTP work at the OSI",
  "application layer", "transport layer", "network layer", "session layer",
  "These protocols serve the user's programs directly (web, file transfer, e-mail), so they belong to the ==application layer== (layer 7).\n"
  "• TCP/UDP → transport layer\n• IP → network layer")

Q("The correct order of the OSI layers, from the bottom (layer 1) to the top (layer 7), is",
  "physical, data link, network, transport, session, presentation, application",
  "physical, network, data link, transport, presentation, session, application",
  "data link, physical, network, session, transport, presentation, application",
  "physical, data link, transport, network, session, application, presentation",
  "Bottom to top: ==Physical, Data link, Network, Transport, Session, Presentation, Application==.\n"
  "Tip: remember 'Please Do Not Throw Sausage Pizza Away'.\n"
  "• Layers 1–3 → network support (hop by hop)\n• Layer 4 → end to end; Layers 5–7 → user support")

Q("A telephone conversation, in which both parties can talk and listen at the same time, is an example of",
  "full-duplex communication", "simplex communication", "half-duplex communication", "multiplexed simplex",
  "Both directions work at the same time, so it is ==full duplex==.\n"
  "• Simplex → one direction only (radio broadcast)\n• Half duplex → both ways, one at a time (walkie-talkie)\n• Full duplex → both ways together (telephone)")
# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-proc-ch.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
from mockfig import render
FIG = render(_m.figs(), _here, os.path.join(_here, ".figcache"))

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'([_^])\{([^}]*)\}', lambda m: ('<sub>%s</sub>' if m.group(1) == '_' else '<sup>%s</sup>') % m.group(2), s)
    return re.sub(r'==(.+?)==', r'<mark class="key">\1</mark>', s)
def rich(s):
    return inline(s).replace("\n", "<br>")
def expl(s):
    body, pts = [], []
    for line in s.split("\n"):
        if line.startswith("• "): pts.append(line[2:])
        elif line.startswith("Tip: "): body.append('<span class="tip">💡 Tip: %s</span>' % inline(line[5:]))
        else: body.append(inline(line))
    out = "<br>".join(body).replace("</span><br>", "</span>")
    if pts:
        out += '<div class="pts"><b>📌 Quick recap</b><ul>' + "".join("<li>%s</li>" % inline(p) for p in pts) + "</ul></div>"
    return out

def counts(items, seed):
    r = random.Random(seed); c = Counter({0: 0, 1: 0, 2: 0, 3: 0})
    for q, opts, e, fig, ci in items:
        if ci is None:
            o = [0, 1, 2, 3]; r.shuffle(o); c[o.index(0)] += 1
        else: c[ci] += 1
    return c

outdir = sys.argv[1]
for ch in CHAPTERS:
    items = ch["qs"]
    seed = min(range(1, 20000), key=lambda s: (max(counts(items, s).values()) - min(counts(items, s).values()), s))
    rng = random.Random(seed)
    qs, answers, nfig = [], Counter(), 0
    for q, opts, e, fig, ci in items:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        assert "==" in e, ("no highlight", q)
        if ci is None:
            order = [0, 1, 2, 3]; rng.shuffle(order)
            opts = [opts[i] for i in order]; a = order.index(0)
        else: a = ci
        answers["ABCD"[a]] += 1
        item = {"type": "mcq", "marks": 1.5, "text": rich(q), "options": [rich(o) for o in opts], "answer": a, "explanation": expl(e)}
        if fig: item["figures"] = [FIG[fig]]; nfig += 1
        qs.append(item)
    assert len(qs) == 30, (ch["n"], len(qs))
    tid = "tnpsc-ae-proc-ch%d" % ch["n"]
    test = {
      "id": tid, "exam": "TNPSC AE",
      "title": "Processors & Communication · Chapter %d – %s" % (ch["n"], ch["title"]),
      "duration": 30, "negativeFraction": 0, "answerNotKnown": True,
      "instructions": [
        "This chapter-wise test covers %s — designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus." % ch["topics"],
        "30 questions · 45 marks · 30 minutes. Each question carries 1½ marks. There is no negative marking.",
        "Each question has options (A) to (D) and (E) Answer not known.",
        "Master one chapter at a time. Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
      ],
      "sections": [{"name": "Chapter %d · %s" % (ch["n"], ch["title"]), "questions": qs}]
    }
    out = ("// TNPSC AE (Electrical) – Digital Processors and Communication, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-proc-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
