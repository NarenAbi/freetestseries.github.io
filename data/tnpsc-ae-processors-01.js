// TNPSC AE (Electrical) – Digital Processors and Communication. Converted from the author's question paper and solution bank PDFs.
(window.TEST_DATA = window.TEST_DATA || {})["tnpsc-ae-processors-01"] = {
 "id": "tnpsc-ae-processors-01",
 "exam": "TNPSC AE",
 "title": "Digital Processors and Communication – Test 1",
 "duration": 90,
 "negativeFraction": 0,
 "answerNotKnown": true,
 "instructions": [
  "100 questions on Digital Processors and Communication, covering 8085/8086 microprocessors, the 8051, peripherals, DSP and communication systems. 90 minutes.",
  "A compact, high-scoring area. A little focused practice here brings quick, reliable marks.",
  "Each question carries 1½ marks (150 marks in all) and has five options, (A) to (E). Choose (E) Answer not known only if you really cannot work it out. There is no negative marking.",
  "The timer keeps running even if you close the page. The test submits itself when the time is over.",
  "After you submit, read the solutions carefully — they explain every step and turn each question into quick revision."
],
 "sections": [
  {
   "name": "Digital Processors and Communication",
   "questions": [
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The 8085 microprocessor has an 8-bit data bus and a 16-bit address bus. The maximum memory it can address directly is",
     "options": [
      "64 KB",
      "16 KB",
      "256 bytes",
      "1 MB"
     ],
     "answer": 0,
     "explanation": "With n address lines a processor can address 2<sup>n</sup> memory locations.<br>2<sup>16</sup> = 65536 locations = 64 KB, with addresses from 0000H to FFFFH.<br>Each location stores 8 bits, as the data bus is 8 bits wide."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the 8085, the lower-order address bus is multiplexed with the data bus (AD<sub>0</sub>–AD<sub>7</sub>). The signal used to separate (latch) the address is",
     "options": [
      "READY",
      "ALE",
      "HOLD",
      "IO/M"
     ],
     "answer": 1,
     "explanation": "During the first T-state of every machine cycle, AD<sub>0</sub>–AD<sub>7</sub> carry the lower 8 bits of the address and ALE (Address Latch Enable) goes high.<br>The falling edge of ALE latches the address into an external latch (such as the 74LS373). For the rest of the cycle the same lines carry data.<br>Multiplexing reduces the number of pins on the chip."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The format of the flag register of the 8085 is shown in the figure. The flag at the bit position marked X (D<sub>4</sub>) is the",
     "options": [
      "Overflow flag",
      "Carry flag",
      "Interrupt flag",
      "Auxiliary carry flag"
     ],
     "answer": 3,
     "explanation": "The 8085 has five flags: S (sign, D<sub>7</sub>), Z (zero, D<sub>6</sub>), AC (auxiliary carry, D<sub>4</sub>), P (parity, D<sub>2</sub>) and CY (carry, D<sub>0</sub>).<br>Bits D<sub>5</sub>, D<sub>3</sub> and D<sub>1</sub> are not used.<br>The auxiliary carry flag is set when there is a carry from bit 3 to bit 4; it is used internally for BCD arithmetic (the DAA instruction).",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The program counter of a microprocessor holds the",
     "options": [
      "Number of instructions executed so far",
      "Result of the last arithmetic operation",
      "Address of the next instruction to be fetched",
      "Address of the top of the stack"
     ],
     "answer": 2,
     "explanation": "The program counter (PC) is a 16-bit register in the 8085. It always points to the memory location of the next byte to be fetched.<br>It is incremented automatically after each byte is fetched, and it is loaded with a new address by jump, call and return instructions.<br>(The address of the top of the stack is held in the stack pointer.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the 8085, the stack pointer is a",
     "options": [
      "16-bit register that holds the address of the top of the stack",
      "8-bit register that holds the address of the top of the stack",
      "16-bit register that holds the next instruction address",
      "8-bit register that holds the flags"
     ],
     "answer": 0,
     "explanation": "The stack is a group of memory locations in RAM used on a last-in, first-out basis. The stack pointer (SP) is a 16-bit register holding the address of the top of the stack. It is decremented by 2 during PUSH and CALL and incremented by 2 during POP and RET."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The vector address of the RST 7.5 interrupt of the 8085 is",
     "options": [
      "0024H",
      "003CH",
      "002CH",
      "0034H"
     ],
     "answer": 1,
     "explanation": "Vector address = interrupt number × 8.<br>RST 7.5: 7.5 × 8 = 60 (decimal) = 003CH.<br>(TRAP = 4.5 × 8 = 0024H; RST 5.5 = 002CH; RST 6.5 = 0034H.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The non-maskable interrupt of the 8085, which also has the highest priority, is",
     "options": [
      "INTR",
      "RST 5.5",
      "RST 7.5",
      "TRAP"
     ],
     "answer": 3,
     "explanation": "TRAP cannot be disabled by the DI instruction or masked by SIM, so it is non-maskable. It is both edge- and level-triggered and is used for emergencies such as power failure.<br>Priority order: TRAP, RST 7.5, RST 6.5, RST 5.5, INTR (lowest). INTR is the only non-vectored interrupt."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of T-states required for a memory read machine cycle of the 8085 is",
     "options": [
      "2",
      "4",
      "3",
      "6"
     ],
     "answer": 2,
     "explanation": "Memory read, memory write, I/O read and I/O write machine cycles each take 3 T-states (T<sub>1</sub>, T<sub>2</sub>, T<sub>3</sub>).<br>The opcode fetch machine cycle takes 4 T-states (6 for a few instructions), the extra time being used for decoding."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The correct sequence of steps in the execution of an instruction by a microprocessor is",
     "options": [
      "Fetch, decode, execute",
      "Decode, fetch, execute",
      "Execute, fetch, decode",
      "Fetch, execute, decode"
     ],
     "answer": 0,
     "explanation": "Fetch: the opcode is read from the memory location addressed by the program counter and placed in the instruction register.<br>Decode: the instruction decoder identifies the operation.<br>Execute: the control unit generates the signals that carry out the operation. The cycle then repeats for the next instruction."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An 8085 system uses a 6 MHz crystal. The time taken to execute an instruction that requires 7 T-states is approximately",
     "options": [
      "1.17 μs",
      "2.33 μs",
      "7 μs",
      "4.67 μs"
     ],
     "answer": 1,
     "explanation": "The internal clock frequency of the 8085 is half the crystal frequency: 6/2 = 3 MHz. One T-state = 1/(3 × 10<sup>6</sup>) = 0.333 μs.<br>Time for 7 T-states = 7 × 0.333 = 2.33 μs."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The 8086 microprocessor has a",
     "options": [
      "8-bit data bus and a 16-bit address bus",
      "16-bit data bus and a 16-bit address bus",
      "32-bit data bus and a 32-bit address bus",
      "16-bit data bus and a 20-bit address bus"
     ],
     "answer": 3,
     "explanation": "The 8086 is a 16-bit microprocessor with a 16-bit data bus (AD<sub>0</sub>–AD<sub>15</sub>) and a 20-bit address bus (A<sub>0</sub>–A<sub>19</sub>).<br>It can address 2<sup>20</sup> = 1 MB of memory."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the 8086, the instruction queue that provides pipelining is located in the",
     "options": [
      "Execution unit",
      "Arithmetic logic unit",
      "Bus interface unit",
      "Flag register"
     ],
     "answer": 2,
     "explanation": "The 8086 is divided into the bus interface unit (BIU) and the execution unit (EU). The BIU contains the segment registers, the instruction pointer, the address adder and a 6-byte first-in first-out instruction queue. It fetches instructions in advance while the EU executes the current one (pipelining).<br>The EU contains the ALU, the general-purpose registers, the flag register and the control circuitry."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In an 8086 system, CS = 2000H and IP = 0100H. The physical address of the next instruction to be fetched is",
     "options": [
      "20100H",
      "2100H",
      "02100H",
      "21000H"
     ],
     "answer": 0,
     "explanation": "Physical address = (segment register × 10H) + offset.<br>Physical address = 2000H × 10H + 0100H = 20000H + 0100H = 20100H.<br>(Multiplying by 10H is the same as shifting the segment value left by four bits.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following is NOT a segment register of the 8086?",
     "options": [
      "CS",
      "BP",
      "SS",
      "ES"
     ],
     "answer": 1,
     "explanation": "The 8086 has four segment registers: CS (code segment), DS (data segment), SS (stack segment) and ES (extra segment).<br>BP (base pointer) is a pointer register used to access data in the stack segment."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The 8086 is configured for minimum mode or maximum mode operation by the",
     "options": [
      "RESET pin",
      "READY pin",
      "ALE pin",
      "MN/MX pin"
     ],
     "answer": 3,
     "explanation": "MN/MX = 1 (connected to +5 V): minimum mode, a single-processor system in which the 8086 itself generates the bus control signals.<br>MN/MX = 0 (grounded): maximum mode, for multiprocessor systems; the control signals are generated by the external 8288 bus controller."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The flag of the 8086 that controls the direction of string operations is the",
     "options": [
      "Trap flag",
      "Interrupt flag",
      "Direction flag",
      "Overflow flag"
     ],
     "answer": 2,
     "explanation": "The 8086 has nine flags: six status flags (CF, PF, AF, ZF, SF, OF) and three control flags (TF, IF, DF).<br>DF = 0: the index registers SI and DI are auto-incremented in string instructions. DF = 1: they are auto-decremented.<br>TF puts the processor in single-step mode; IF enables or disables the maskable interrupt."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The 8051 is",
     "options": [
      "An 8-bit microcontroller",
      "A 16-bit microprocessor",
      "A 4-bit microcontroller",
      "A 32-bit RISC processor"
     ],
     "answer": 0,
     "explanation": "The 8051 is an 8-bit microcontroller: CPU, memory, I/O ports, timers and serial port are on a single chip.<br>It has 4 KB of ROM, 128 bytes of RAM, four 8-bit I/O ports, two 16-bit timers, five interrupt sources and a full-duplex serial port."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The on-chip RAM and ROM of the standard 8051 microcontroller are respectively",
     "options": [
      "256 bytes and 8 KB",
      "128 bytes and 4 KB",
      "64 bytes and 2 KB",
      "128 bytes and 64 KB"
     ],
     "answer": 1,
     "explanation": "The 8051 has 128 bytes of internal RAM (00H to 7FH) and 4 KB of internal program memory (ROM).<br>It can be expanded to 64 KB of external program memory and 64 KB of external data memory. (The 8052 has 256 bytes of RAM and 8 KB of ROM.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of timers/counters in the 8051 and their size are",
     "options": [
      "One 16-bit timer",
      "Two 8-bit timers",
      "Three 16-bit timers",
      "Two 16-bit timers"
     ],
     "answer": 3,
     "explanation": "The 8051 has two 16-bit timer/counters, Timer 0 and Timer 1, each made of two 8-bit registers (TH and TL).<br>They are controlled through the TMOD and TCON registers and work in four modes (0 to 3)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of interrupt sources in the 8051 microcontroller is",
     "options": [
      "2",
      "3",
      "5",
      "8"
     ],
     "answer": 2,
     "explanation": "The five interrupt sources are: external interrupt 0 (INT0), timer 0 overflow, external interrupt 1 (INT1), timer 1 overflow and the serial port (RI/TI).<br>They are enabled through the IE register and their priorities are set through the IP register."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The register banks of the 8051 are selected by the bits RS<sub>1</sub> and RS<sub>0</sub>, which are in the",
     "options": [
      "PSW register",
      "TMOD register",
      "SCON register",
      "PCON register"
     ],
     "answer": 0,
     "explanation": "The 8051 has four register banks, each containing registers R0 to R7, in internal RAM locations 00H to 1FH.<br>Bits RS<sub>1</sub> and RS<sub>0</sub> (bits 4 and 3) of the program status word (PSW) select the active bank. Bank 0 is selected on reset."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The port of the 8051 that requires external pull-up resistors when used as an I/O port, and which also serves as the multiplexed lower address/data bus, is",
     "options": [
      "Port 1",
      "Port 0",
      "Port 2",
      "Port 3"
     ],
     "answer": 1,
     "explanation": "Port 0 has open-drain outputs with no internal pull-ups, so external pull-up resistors are needed when it is used for I/O.<br>With external memory, Port 0 carries the multiplexed lower address and data (AD<sub>0</sub>–AD<sub>7</sub>) and Port 2 the higher address byte.<br>Port 3 pins have alternate functions (RXD, TXD, INT0, INT1, T0, T1, WR, RD)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An 8051 uses a 12 MHz crystal. The maximum delay that can be obtained from a timer in mode 1 (16-bit mode) in a single run is approximately",
     "options": [
      "256 μs",
      "8.19 ms",
      "1 s",
      "65.5 ms"
     ],
     "answer": 3,
     "explanation": "One machine cycle of the 8051 = 12 oscillator periods, so the timer clock = 12 MHz/12 = 1 MHz, i.e. 1 μs per count.<br>In mode 1 the timer is 16 bits wide and counts up to 65536 before overflowing. Maximum delay = 65536 × 1 μs = 65.536 ms ≈ 65.5 ms."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Match List I (8085 instruction) with List II (addressing mode) and select the correct answer:<table class=\"match\"><tr><th>List I</th><th>List II</th></tr><tr><td>(a) MOV A, M</td><td>1. Direct</td></tr><tr><td>(b) LXI H, 2050H</td><td>2. Implicit</td></tr><tr><td>(c) LDA 2050H</td><td>3. Register indirect</td></tr><tr><td>(d) CMA</td><td>4. Immediate</td></tr></table>",
     "options": [
      "a-1, b-4, c-3, d-2",
      "a-3, b-1, c-4, d-2",
      "a-3, b-4, c-1, d-2",
      "a-4, b-3, c-1, d-2"
     ],
     "answer": 2,
     "explanation": "MOV A, M: the operand is in the memory location whose address is in the HL pair: register indirect addressing (a-3).<br>LXI H, 2050H: the 16-bit data is given in the instruction itself: immediate addressing (b-4).<br>LDA 2050H: the address of the operand is given in the instruction: direct addressing (c-1).<br>CMA: the operand (accumulator) is implied by the opcode: implicit addressing (d-2)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The 8085 instruction MVI A, 32H is a",
     "options": [
      "Two-byte instruction",
      "One-byte instruction",
      "Three-byte instruction",
      "Four-byte instruction"
     ],
     "answer": 0,
     "explanation": "MVI A, 32H consists of the opcode (first byte) and the 8-bit data 32H (second byte). One-byte instructions have no data or address (MOV A, B; ADD B). Three-byte instructions carry a 16-bit address or data (LXI H, 2050H; JMP 2000H; LDA 2050H)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In an 8085 system the accumulator contains 50H and register B contains 40H. After the instruction MOV A, B is executed, the contents of A and B are respectively",
     "options": [
      "50H and 40H",
      "40H and 40H",
      "40H and 50H",
      "50H and 50H"
     ],
     "answer": 1,
     "explanation": "MOV A, B copies the contents of the source register B into the destination register A. The source is not changed.<br>After execution: A = 40H and B = 40H. No flags are affected."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The following 8085 instructions are executed in sequence:<br><code class=\"asm\">MVI A, 3AH</code><br><code class=\"asm\">ADI 48H</code><br>The contents of the accumulator, the sign flag and the carry flag after execution are",
     "options": [
      "82H, S = 0, CY = 1",
      "72H, S = 0, CY = 0",
      "82H, S = 0, CY = 0",
      "82H, S = 1, CY = 0"
     ],
     "answer": 3,
     "explanation": "3AH = 0011 1010 and 48H = 0100 1000.<br>Sum = 1000 0010 = 82H, with no carry out of bit 7, so CY = 0.<br>Bit D<sub>7</sub> of the result is 1, so S = 1.<br>(Also Z = 0; AC = 1, since A + 8 gives a carry from bit 3; P = 1, since 82H has two 1s.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The following 8085 instructions are executed in sequence:<br><code class=\"asm\">XRA A</code><br><code class=\"asm\">DCR A</code><br>The contents of the accumulator after execution are",
     "options": [
      "00H",
      "01H",
      "FFH",
      "FEH"
     ],
     "answer": 2,
     "explanation": "XRA A: exclusive-OR of the accumulator with itself gives 00H (it also clears the carry flag).<br>DCR A: 00H − 01H = FFH (the result wraps around).<br>Accumulator = FFH. (DCR does not affect the carry flag; the sign flag is set.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The 8085 instructions INR and DCR affect all the flags except the",
     "options": [
      "Carry flag",
      "Zero flag",
      "Sign flag",
      "Parity flag"
     ],
     "answer": 0,
     "explanation": "INR and DCR modify S, Z, AC and P according to the result, but they leave the carry flag unchanged.<br>(INX and DCX, which act on register pairs, affect no flags at all.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "After the following 8085 instructions are executed, the data 25H is stored in:<br><code class=\"asm\">LXI H, 2050H</code><br><code class=\"asm\">MVI M, 25H</code>",
     "options": [
      "Register H",
      "Memory location 2050H",
      "Register L",
      "The accumulator"
     ],
     "answer": 1,
     "explanation": "LXI H, 2050H loads the HL pair with 2050H (H = 20H, L = 50H).<br>M refers to the memory location whose address is in the HL pair.<br>MVI M, 25H therefore stores 25H in memory location 2050H."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The stack pointer of an 8085 contains 2400H. After the instruction PUSH B is executed, the stack pointer contains",
     "options": [
      "2402H",
      "2401H",
      "23FFH",
      "23FEH"
     ],
     "answer": 3,
     "explanation": "PUSH B: SP is decremented and register B is stored at (SP); SP is decremented again and register C is stored at (SP).<br>The stack pointer is therefore decremented by 2.<br>SP = 2400H − 2 = 23FEH. (B is stored at 23FFH and C at 23FEH.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "When a CALL instruction is executed in the 8085,",
     "options": [
      "The contents of the accumulator are saved on the stack",
      "The stack pointer is incremented by 2",
      "The address of the next instruction is saved on the stack and the program jumps to the subroutine",
      "The flags are cleared"
     ],
     "answer": 2,
     "explanation": "CALL is a three-byte instruction. The 16-bit address of the instruction following the CALL (the return address, held in the program counter) is pushed on to the stack, and the stack pointer is decremented by 2.<br>The program counter is then loaded with the subroutine address.<br>RET pops the return address from the stack back into the program counter."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the following 8085 program, the number of times the instruction DCR B is executed is:<br><code class=\"asm\">MVI B, 05H</code><br><code class=\"asm\">LOOP: DCR B</code><br><code class=\"asm\">JNZ LOOP</code><br><code class=\"asm\">HLT</code>",
     "options": [
      "5",
      "4",
      "6",
      "Infinite"
     ],
     "answer": 0,
     "explanation": "B is loaded with 05H.<br>Each pass through the loop decrements B by one: 04H, 03H, 02H, 01H, 00H. JNZ jumps back to LOOP as long as the zero flag is not set. After the fifth decrement B = 00H, the zero flag is set and the loop ends.<br>DCR B is executed 5 times."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The accumulator of an 8085 contains 85H. After the instruction RLC is executed, the contents of the accumulator and the carry flag are",
     "options": [
      "0AH and CY = 1",
      "0BH and CY = 1",
      "0BH and CY = 0",
      "C2H and CY = 1"
     ],
     "answer": 1,
     "explanation": "85H = 1000 0101.<br>RLC rotates the accumulator left by one bit; bit D<sub>7</sub> goes to both the carry flag and bit D<sub>0</sub>. Result = 0000 1011 = 0BH, and CY = 1 (the old D<sub>7</sub>)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the 8051 instruction MOV A, #55H, the addressing mode is",
     "options": [
      "Register addressing",
      "Direct addressing",
      "Indirect addressing",
      "Immediate addressing"
     ],
     "answer": 3,
     "explanation": "The symbol # indicates that the operand is the data itself, which is part of the instruction: immediate addressing.<br>The accumulator is loaded with 55H. (MOV A, 55H, without the #, would be direct addressing: A is loaded with the contents of RAM location 55H.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of address lines required to address a 32 KB memory is",
     "options": [
      "12",
      "16",
      "15",
      "32"
     ],
     "answer": 2,
     "explanation": "32 KB = 32 × 1024 = 32768 = 2<sup>15</sup> locations.<br>Hence 15 address lines (A<sub>0</sub>–A<sub>14</sub>) are required."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In I/O-mapped I/O (peripheral-mapped I/O) of the 8085, the maximum number of input or output devices that can be addressed is",
     "options": [
      "256",
      "64",
      "65536",
      "16"
     ],
     "answer": 0,
     "explanation": "In I/O-mapped I/O the device address is 8 bits long and the IN and OUT instructions are used, with IO/M high.<br>2<sup>8</sup> = 256 input ports and 256 output ports can be addressed.<br>(In memory-mapped I/O the devices have 16-bit addresses and are accessed with memory instructions such as STA and MOV M, A.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of 4 K × 8 memory chips required to build a 32 K × 8 memory is",
     "options": [
      "4",
      "8",
      "16",
      "32"
     ],
     "answer": 1,
     "explanation": "Number of chips = total capacity/capacity of one chip = (32 K × 8)/(4 K × 8) = 8. Each chip needs 12 address lines; the remaining 3 address lines are decoded (for example by a 3-to-8 decoder) to select one of the 8 chips."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The 8255 programmable peripheral interface has",
     "options": [
      "Two 8-bit ports",
      "Four 8-bit ports",
      "One 16-bit port",
      "Three 8-bit ports"
     ],
     "answer": 3,
     "explanation": "The 8255 has three 8-bit ports: Port A, Port B and Port C, giving 24 I/O lines. Port C can be split into two 4-bit ports (upper and lower).<br>The ports are arranged as Group A (Port A and upper Port C) and Group B (Port B and lower Port C)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An 8255 is to be programmed in mode 0 with Port A as input and Ports B and C as output. The control word is",
     "options": [
      "80H",
      "9BH",
      "90H",
      "82H"
     ],
     "answer": 2,
     "explanation": "Control word format (I/O mode): D<sub>7</sub> = 1; D<sub>6</sub>D<sub>5</sub> = mode of Port A; D<sub>4</sub> = Port A (1 = input); D<sub>3</sub> = Port C upper; D<sub>2</sub> = mode of Port B; D<sub>1</sub> = Port B; D<sub>0</sub> = Port C lower. Mode 0 for both groups: D<sub>6</sub>D<sub>5</sub> = 00, D<sub>2</sub> = 0. Port A input: D<sub>4</sub> = 1. Ports B and C output:<br>D<sub>3</sub> = D<sub>1</sub> = D<sub>0</sub> = 0.<br>Control word = 1001 0000 = 90H.<br>(80H makes all ports outputs; 9BH makes all ports inputs.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The bit set/reset (BSR) mode of the 8255 is used to set or reset the individual bits of",
     "options": [
      "Port C",
      "Port A",
      "Port B",
      "The control register"
     ],
     "answer": 0,
     "explanation": "When bit D<sub>7</sub> of the control word is 0, the 8255 is in BSR mode.<br>Bits D<sub>3</sub>D<sub>2</sub>D<sub>1</sub> select one of the eight bits of Port C, and D<sub>0</sub> sets (1) or resets (0) that bit. BSR mode does not disturb the I/O mode already programmed."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The mode of the 8255 that provides bidirectional data transfer with handshaking, and which is available only for Port A, is",
     "options": [
      "Mode 0",
      "Mode 2",
      "Mode 1",
      "BSR mode"
     ],
     "answer": 1,
     "explanation": "Mode 0: simple input/output without handshaking.<br>Mode 1: strobed input/output with handshaking, for Ports A and B.<br>Mode 2: strobed bidirectional bus, for Port A only; five lines of Port C are used for the handshake signals."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The 8253 programmable interval timer contains",
     "options": [
      "Two 8-bit counters",
      "One 16-bit counter",
      "Four 16-bit counters",
      "Three independent 16-bit counters"
     ],
     "answer": 3,
     "explanation": "The 8253 has three identical 16-bit down counters (counter 0, 1 and 2), each with its own CLK, GATE and OUT pins.<br>Each counter can be programmed independently in one of six modes (mode 0 to mode 5) through the control word."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The mode of the 8253 in which a counter works as a square-wave generator is",
     "options": [
      "Mode 0",
      "Mode 1",
      "Mode 3",
      "Mode 5"
     ],
     "answer": 2,
     "explanation": "Mode 0: interrupt on terminal count. Mode 1: programmable one-shot. Mode 2: rate generator (divide-by-N).<br>Mode 3: square-wave generator. Mode 4: software-triggered strobe. Mode 5: hardware-triggered strobe."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A counter of the 8253 operating in mode 3 is supplied with a 2 MHz clock. The count to be loaded to obtain a 1 kHz square wave is",
     "options": [
      "2000",
      "1000",
      "500",
      "4000"
     ],
     "answer": 0,
     "explanation": "Output frequency = clock frequency/count.<br>Count = (2 × 10<sup>6</sup>)/(1 × 10<sup>3</sup>) = 2000 (decimal) = 07D0H."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the 8279 keyboard/display interface, the lines used to scan both the keyboard matrix and the display digits are the",
     "options": [
      "Return lines RL<sub>0</sub>–RL<sub>7</sub>",
      "Scan lines SL<sub>0</sub>–SL<sub>3</sub>",
      "Output lines OUT A<sub>0</sub>–OUT A<sub>3</sub>",
      "Data lines DB<sub>0</sub>–DB<sub>7</sub>"
     ],
     "answer": 1,
     "explanation": "The four scan lines SL<sub>0</sub>–SL<sub>3</sub> scan the columns of the keyboard matrix and, at the same time, select the display digits.<br>The return lines RL<sub>0</sub>–RL<sub>7</sub> sense the key closures; OUT A and OUT B carry the display data."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The keyboard FIFO of the 8279 can store up to",
     "options": [
      "2 key codes",
      "4 key codes",
      "16 key codes",
      "8 key codes"
     ],
     "answer": 3,
     "explanation": "The 8279 has an 8 × 8 first-in first-out RAM that holds up to 8 key codes until the processor reads them.<br>It also provides key debouncing, two-key lockout and N-key rollover, and relieves the processor of keyboard scanning."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The maximum number of seven-segment display digits that the 8279 can drive in the encoded scan mode is",
     "options": [
      "4",
      "8",
      "16",
      "32"
     ],
     "answer": 2,
     "explanation": "The 8279 has a 16 × 8 display RAM. In the encoded mode the four scan lines are decoded externally (4-to-16) to select up to 16 digits.<br>The display is refreshed automatically by the 8279."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The 8257 is a",
     "options": [
      "Four-channel programmable DMA controller",
      "Programmable interrupt controller",
      "Programmable communication interface",
      "Programmable keyboard interface"
     ],
     "answer": 0,
     "explanation": "The 8257 is a programmable DMA controller with four independent channels, each having a 16-bit address register and a 14-bit terminal count register.<br>(8259: interrupt controller; 8251: USART; 8279: keyboard/display interface.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a direct memory access operation, the DMA controller obtains control of the system buses from the 8085 by using the",
     "options": [
      "INTR and INTA signals",
      "HOLD and HLDA signals",
      "READY signal",
      "SID and SOD signals"
     ],
     "answer": 1,
     "explanation": "The DMA controller sends a HOLD request to the microprocessor.<br>The processor completes the current machine cycle, floats its address, data and control buses and replies with HLDA (hold acknowledge).<br>The controller then transfers data directly between the I/O device and the memory, which is much faster than transfer through the processor."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "ARM processors are based on",
     "options": [
      "A CISC architecture with a very large instruction set",
      "An 8-bit accumulator-based architecture",
      "A stack-based architecture",
      "A 32-bit RISC architecture"
     ],
     "answer": 3,
     "explanation": "ARM (Advanced RISC Machine) is a 32-bit reduced instruction set computer architecture.<br>Features: fixed-length instructions, load-store architecture (only load and store instructions access memory), a large register set, pipelining and conditional execution. Its low power consumption makes it the dominant processor for mobile and embedded systems."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In an ARM processor, the register R15 is used as the",
     "options": [
      "Stack pointer",
      "Link register",
      "Program counter",
      "Status register"
     ],
     "answer": 2,
     "explanation": "ARM has 16 registers (R0 to R15) visible in any mode.<br>R13 is the stack pointer (SP), R14 is the link register (LR), which holds the return address of a subroutine, and R15 is the program counter (PC).<br>The status flags are held in the current program status register (CPSR)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "PIC microcontrollers use the",
     "options": [
      "Harvard architecture, with separate program and data memories",
      "Von Neumann architecture, with a common memory",
      "Stack-only architecture",
      "Dataflow architecture"
     ],
     "answer": 0,
     "explanation": "In the Harvard architecture the program memory and the data memory are separate, with separate buses.<br>An instruction can therefore be fetched while the previous one is being executed (pipelining), and the instruction word can be wider than the data word (12, 14 or 16 bits for 8-bit data).<br>PIC microcontrollers (by Microchip) are RISC devices; the PIC16 family has only 35 instructions."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a PIC microcontroller, the register that serves the purpose of an accumulator is the",
     "options": [
      "STATUS register",
      "W (working) register",
      "FSR register",
      "PCL register"
     ],
     "answer": 1,
     "explanation": "The W register is the working register: one operand of every arithmetic and logic operation is in W, and the result can be placed in W or in a file register.<br>The data memory locations are called file registers. STATUS holds the flags, FSR is used for indirect addressing and PCL is the lower byte of the program counter."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A periodic signal such as a sinusoid of infinite duration is",
     "options": [
      "An energy signal",
      "Neither an energy signal nor a power signal",
      "Both an energy and a power signal",
      "A power signal"
     ],
     "answer": 3,
     "explanation": "An energy signal has finite energy and zero average power. A power signal has finite, non-zero average power and infinite energy.<br>A periodic signal lasts for all time, so its energy is infinite, but its average power over a period is finite. It is therefore a power signal."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The fundamental period of the signal x(t) = sin(40πt) is",
     "options": [
      "0.025 s",
      "0.1 s",
      "0.05 s",
      "20 s"
     ],
     "answer": 2,
     "explanation": "Compare with sin(ω<sub>0</sub>t): ω<sub>0</sub> = 40π rad/s.<br>T = 2π/ω<sub>0</sub> = 2π/(40π) = 0.05 s.<br>(The frequency is 20 Hz.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The fundamental period of the discrete-time signal x(n) = cos(πn/2) + cos(πn/3) is",
     "options": [
      "12",
      "6",
      "4",
      "24"
     ],
     "answer": 0,
     "explanation": "For cos(πn/2): ω = π/2, so N<sub>1</sub> = 2π/(π/2) = 4.<br>For cos(πn/3): ω = π/3, so N<sub>2</sub> = 2π/(π/3) = 6.<br>The sum is periodic with the least common multiple of the two periods: N = LCM(4, 6) = 12."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The even component of a signal x(t) is given by",
     "options": [
      "[x(t) − x(−t)]/2",
      "[x(t) + x(−t)]/2",
      "x(t) x(−t)",
      "x(t) + x(−t)"
     ],
     "answer": 1,
     "explanation": "Any signal can be written as the sum of an even part and an odd part: x(t) = x<sub>e</sub>(t) + x<sub>o</sub>(t). x<sub>e</sub>(t) = [x(t) + x(−t)]/2 and x<sub>o</sub>(t) = [x(t) − x(−t)]/2."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The system described by y(t) = t x(t) is",
     "options": [
      "Non-linear and time-invariant",
      "Non-linear and time-variant",
      "Linear and time-invariant",
      "Linear and time-variant"
     ],
     "answer": 3,
     "explanation": "Linearity: for the input a x<sub>1</sub>(t) + b x<sub>2</sub>(t) the output is t[a x<sub>1</sub>(t) + b x<sub>2</sub>(t)] = a y<sub>1</sub>(t) + b y<sub>2</sub>(t), so the system is linear.<br>Time invariance: for the delayed input x(t − t<sub>0</sub>) the output is t x(t − t<sub>0</sub>), but the delayed output is y(t − t<sub>0</sub>) = (t − t<sub>0</sub>) x(t − t<sub>0</sub>).<br>They are not equal, so the system is time-variant."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A system is said to be causal if its output at any instant depends on",
     "options": [
      "Future values of the input only",
      "Present and future values of the input",
      "Present and past values of the input only",
      "All values of the input"
     ],
     "answer": 2,
     "explanation": "A causal (non-anticipative) system does not respond before the input is applied. Example: y(n) = x(n) + x(n − 1) is causal; y(n) = x(n) + x(n + 1) is non-causal. For an LTI system, causality requires h(n) = 0 for n &lt; 0."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A discrete-time LTI system with impulse response h(n) is BIBO stable if",
     "options": [
      "Σ |h(n)| is finite",
      "h(n) = 0 for n &lt; 0",
      "h(n) is periodic",
      "Σ h(n) = 0"
     ],
     "answer": 0,
     "explanation": "A system is bounded-input bounded-output stable if every bounded input gives a bounded output.<br>For an LTI system the necessary and sufficient condition is that the impulse response is absolutely summable: Σ |h(n)| &lt; ∞.<br>Equivalently, all the poles of H(z) of a causal system must lie inside the unit circle."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The Nyquist sampling rate for the signal x(t) = cos(200πt) + cos(600πt) is",
     "options": [
      "300 Hz",
      "600 Hz",
      "400 Hz",
      "1200 Hz"
     ],
     "answer": 1,
     "explanation": "The frequencies present are 200π/2π = 100 Hz and 600π/2π = 300 Hz.<br>Highest frequency f<sub>m</sub> = 300 Hz.<br>Nyquist rate = 2f<sub>m</sub> = 600 Hz. Sampling below this rate causes aliasing."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The sequence x(n) shown in the figure has four samples, for n = 0 to 3. The value X(0) of its 4-point DFT is",
     "options": [
      "4",
      "2.5",
      "0",
      "10"
     ],
     "answer": 3,
     "explanation": "X(k) = Σ x(n) e<sup>−j2πkn/N</sup>, summed from n = 0 to N − 1.<br>For k = 0 the exponential is 1, so X(0) is the sum of all the samples.<br>X(0) = 1 + 2 + 3 + 4 = 10.",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For an 8-point DFT of a real sequence, X(1) = 2 − j3. The value of X(7) is",
     "options": [
      "2 − j3",
      "−2 + j3",
      "2 + j3",
      "−2 − j3"
     ],
     "answer": 2,
     "explanation": "For a real sequence the DFT has conjugate symmetry: X(N − k) = X*(k).<br>X(7) = X(8 − 1) = X*(1) = (2 − j3)* = 2 + j3."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the N-point DFT of x(n) is X(k), the DFT of the circularly shifted sequence x((n − m))<sub>N</sub> is",
     "options": [
      "X(k) e<sup>−j2πkm/N</sup>",
      "X(k − m)",
      "X(k) e<sup>j2πkm/N</sup>",
      "X(k)/m"
     ],
     "answer": 0,
     "explanation": "Circular time-shift property: a circular shift of m samples in time multiplies the DFT by a linear-phase term.<br>DFT{x((n − m))<sub>N</sub>} = X(k) e<sup>−j2πkm/N</sup>.<br>The magnitude |X(k)| is unchanged; only the phase changes."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The multiplication of the N-point DFTs of two sequences, X<sub>1</sub>(k) X<sub>2</sub>(k), corresponds in the time domain to their",
     "options": [
      "Linear convolution",
      "Circular convolution",
      "Multiplication",
      "Correlation"
     ],
     "answer": 1,
     "explanation": "DFT{x<sub>1</sub>(n) ⊛ x<sub>2</sub>(n)} = X<sub>1</sub>(k) X<sub>2</sub>(k), where ⊛ denotes N-point circular convolution. This is because the DFT treats the sequences as periodic with period N.<br>Linear convolution is obtained from it by zero-padding both sequences to a length of at least L + M − 1."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The 4-point DFT of the sequence x(n) = {1, 1, 1, 1} is",
     "options": [
      "{1, 1, 1, 1}",
      "{4, 4, 4, 4}",
      "{0, 0, 0, 4}",
      "{4, 0, 0, 0}"
     ],
     "answer": 3,
     "explanation": "X(0) = 1 + 1 + 1 + 1 = 4.<br>X(1) = 1 + (−j) + (−1) + (j) = 0.<br>X(2) = 1 − 1 + 1 − 1 = 0.<br>X(3) = 1 + j − 1 − j = 0.<br>X(k) = {4, 0, 0, 0}: a constant sequence has only a DC component. (Conversely, the DFT of the unit sample δ(n) is {1, 1, 1, 1}.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A signal sampled at 8 kHz is analysed using a 64-point DFT. The frequency resolution (spacing between DFT bins) is",
     "options": [
      "64 Hz",
      "8 Hz",
      "125 Hz",
      "512 Hz"
     ],
     "answer": 2,
     "explanation": "Frequency resolution Δf = f<sub>s</sub>/N.<br>Δf = 8000/64 = 125 Hz.<br>The k-th DFT sample corresponds to the frequency k f<sub>s</sub>/N."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of complex multiplications required to compute a 64-point DFT using the radix-2 FFT algorithm is",
     "options": [
      "192",
      "4096",
      "384",
      "64"
     ],
     "answer": 0,
     "explanation": "Radix-2 FFT: number of complex multiplications = (N/2) log<sub>2</sub>N.<br>For N = 64: (64/2) × 6 = 32 × 6 = 192.<br>(Direct computation of the DFT needs N<sup>2</sup> = 4096 multiplications.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of stages of computation in a radix-2 FFT of a 16-point sequence is",
     "options": [
      "2",
      "4",
      "8",
      "16"
     ],
     "answer": 1,
     "explanation": "Number of stages = log<sub>2</sub>N = log<sub>2</sub>16 = 4.<br>Each stage has N/2 = 8 butterflies, so there are 32 butterflies in all."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In an 8-point radix-2 FFT, the bit-reversed position of the sample with index 3 is",
     "options": [
      "3",
      "4",
      "5",
      "6"
     ],
     "answer": 3,
     "explanation": "For N = 8 the indices are written as 3-bit numbers.<br>Index 3 = 011. Reversing the bits gives 110 = 6.<br>(Input order after bit reversal: 0, 4, 2, 6, 1, 5, 3, 7.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the decimation-in-time (DIT) radix-2 FFT algorithm,",
     "options": [
      "The input is in natural order and the output is in bit-reversed order",
      "Both the input and the output are in natural order",
      "The input is in bit-reversed order and the output is in natural order",
      "N need not be a power of 2"
     ],
     "answer": 2,
     "explanation": "In the DIT algorithm the time sequence is repeatedly split into even- and odd-indexed samples, so the input must be arranged in bit-reversed order; the output X(k) comes out in natural order.<br>In the decimation-in-frequency (DIF) algorithm the input is in natural order and the output is in bit-reversed order.<br>Both require N to be a power of 2."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Consider the following statements about FIR filters:<br>1. They are always stable.<br>2. They can be designed to have an exactly linear phase.<br>3. They use feedback of past outputs.<br>Which of the statements given above are correct?",
     "options": [
      "1 and 2 only",
      "2 and 3 only",
      "1 and 3 only",
      "1, 2 and 3"
     ],
     "answer": 0,
     "explanation": "Statement 1 is correct: the transfer function of an FIR filter has all its poles at the origin of the z-plane, so it is always stable.<br>Statement 2 is correct: with a symmetric or antisymmetric impulse response the phase is exactly linear.<br>Statement 3 is wrong: an FIR filter is non-recursive; its output depends only on present and past inputs. Feedback is used in IIR filters."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An FIR filter of length N has linear phase if its impulse response satisfies",
     "options": [
      "h(n) = h(n − 1)",
      "h(n) = ±h(N − 1 − n)",
      "h(n) = 0 for all n",
      "h(n) = h(n) u(−n)"
     ],
     "answer": 1,
     "explanation": "Linear phase requires the impulse response to be symmetric, h(n) = h(N − 1 − n), or antisymmetric, h(n) = −h(N − 1 − n), about its mid-point.<br>The phase is then θ(ω) = −ω(N − 1)/2 (plus a constant π/2 in the antisymmetric case), i.e. a constant group delay of (N − 1)/2 samples."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The oscillations (ripples) that appear near the band edges when the ideal impulse response is abruptly truncated by a rectangular window are known as the",
     "options": [
      "Aliasing effect",
      "Warping effect",
      "Limit cycle oscillations",
      "Gibbs phenomenon"
     ],
     "answer": 3,
     "explanation": "Truncating the infinite ideal impulse response is equivalent to multiplying it by a rectangular window, i.e. convolving the ideal frequency response with a sinc-like function.<br>This gives ripples in the pass band and the stop band and an overshoot of about 9% near the discontinuity, whose height does not reduce as N is increased: the Gibbs phenomenon.<br>It is reduced by using tapered windows such as Hamming, Hanning or Blackman."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The FIR filter described by y(n) = 0.5 x(n) + 0.5 x(n − 1) is a",
     "options": [
      "High-pass filter",
      "Band-pass filter",
      "Low-pass filter",
      "Band-stop filter"
     ],
     "answer": 2,
     "explanation": "H(e<sup>jω</sup>) = 0.5 + 0.5 e<sup>−jω</sup> = e<sup>−jω/2</sup> cos(ω/2).<br>|H| = cos(ω/2): it is 1 at ω = 0 and 0 at ω = π.<br>The filter passes low frequencies and blocks high frequencies: a low-pass (two-point moving average) filter."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An IIR filter differs from an FIR filter in that an IIR filter",
     "options": [
      "Is recursive, its output depending on past outputs as well as inputs",
      "Always has an exactly linear phase",
      "Has a finite-duration impulse response",
      "Has no poles"
     ],
     "answer": 0,
     "explanation": "An IIR filter has feedback: y(n) = Σ b<sub>k</sub>x(n − k) − Σ a<sub>k</sub>y(n − k), so its impulse response is of infinite duration.<br>It has poles away from the origin, so stability must be checked. It needs a lower order than an FIR filter for the same magnitude specification, but its phase is not linear. IIR filters are usually designed from analog Butterworth or Chebyshev prototypes."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Assertion (A) : The bilinear transformation method of IIR filter design does not suffer from aliasing.<br>Reason (R) : It maps the entire jΩ axis of the s-plane exactly once on to the unit circle of the z-plane.",
     "options": [
      "Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
      "(A) is true but (R) is false",
      "(A) is false but (R) is true"
     ],
     "answer": 0,
     "explanation": "Bilinear transformation: s = (2/T)(1 − z<sup>−1</sup>)/(1 + z<sup>−1</sup>).<br>The whole jΩ axis (−∞ to +∞) is mapped once around the unit circle, and the left half of the s-plane inside it, so the mapping is one-to-one and there is no aliasing.<br>Both statements are true and (R) explains (A). The price is frequency warping, Ω = (2/T) tan(ω/2), which is corrected by prewarping.<br>(The impulse invariance method suffers from aliasing.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The magnitude response of a Butterworth low-pass filter is",
     "options": [
      "Equiripple in the pass band",
      "Maximally flat in the pass band and monotonic in both the pass band and the stop band",
      "Equiripple in the stop band",
      "Equiripple in both the pass band and the stop band"
     ],
     "answer": 1,
     "explanation": "|H(jΩ)|<sup>2</sup> = 1/(1 + (Ω/Ω<sub>c</sub>)<sup>2N</sup>).<br>The first 2N − 1 derivatives of the magnitude are zero at Ω = 0, so the response is maximally flat; it decreases monotonically with frequency.<br>At the cut-off frequency Ω<sub>c</sub> the magnitude is 1/√2 (−3 dB) for every order N. The poles lie on a circle of radius Ω<sub>c</sub>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The roll-off rate of a fourth-order Butterworth low-pass filter in the stop band is",
     "options": [
      "20 dB/decade",
      "40 dB/decade",
      "60 dB/decade",
      "80 dB/decade"
     ],
     "answer": 3,
     "explanation": "For Ω &gt;&gt; Ω<sub>c</sub>, |H| ≈ (Ω<sub>c</sub>/Ω)<sup>N</sup>, so the attenuation increases at 20N dB/decade (6N dB/octave).<br>For N = 4: 20 × 4 = 80 dB/decade."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The magnitude response of a low-pass filter is shown in the figure. The filter is a",
     "options": [
      "Butterworth filter",
      "Chebyshev Type II filter",
      "Chebyshev Type I filter",
      "Moving-average FIR filter"
     ],
     "answer": 2,
     "explanation": "The response has equal ripples in the pass band and falls monotonically in the stop band. This is the characteristic of a Chebyshev Type I filter: |H(jΩ)|<sup>2</sup> = 1/(1 + ε<sup>2</sup>T<sub>N</sub><sup>2</sup>(Ω/Ω<sub>c</sub>)). A Butterworth filter has no ripples at all. A Chebyshev Type II (inverse Chebyshev) filter is monotonic in the pass band and has ripples in the stop band.",
     "figures": [
      "data:image/png;base64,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EvqVV16RD8jLyxNC3HPPPdLLkpKS0NDQ1q1byx86LhLat5KTk+WEDuQP5ezsbOVdVWFhYTNmzFAmmcvl+vDDD4UQzz//vLzn3LlzTZs2jYqKktJa8vPPPwcFBXXv3l3eKYRo37698lTSHLQnnniipvJICf3qq68qd44dO1ZKU+ll7R8Frn8ndHl5ubxn4sSJQojPP/9cerlp0yYhxKhRo5RXIaHVRS+31l28ePHEiRNWq3Xp0qUjRowICgp6++235dUDOnXq9Otf/1o+uEWLFtKPSC9v3LhRXl6ufKqgvOSINPD8wQcfVFZWSnumTp0aGhrqecH69+/fvXv3c+fO7d27V9rz4osvyt2AUmHKy8trmXPUtWtX8e9hPyHEZ599dv369dGjRzfETCh/EhQU1EDzdx555BF5+/3332+IS+hCfHx8fn7+ihUr7r33XiGEw+F4//33e/Xq9d1339XyU1u2bLl27dp9992n/N+Jjo7u2bPnkSNHfvzxx5p+cOrUqUKIzZs331IhH3/8cSHEF198Ib2s/aOgWm4V8OOPPxZCPProo7dUDDQoElrrFi1a1Ldv3wceeGD16tUTJ07cs2dP1aUDfvrpp2+//TYjI2PPnj3K/VKNfeKJJ0aMGLF27dqysjL5rV/84hctW7aUPnf+/Oc/nzp1qg5l6969uxCiqKhI3nPlypV9+/bt2LHjs88+U16uWm4rb0hNaqnnAKqIi4szmUzSttVqlf5HAlNYWNjMmTNzc3OPHj2alJQUGhp68eJFi8UijzdXlZ+fL4S444473PZHR0cLIWpZxqBr167BwcEXL150m5NRu6q1T9T8UVAtKqD2kdBa99Zbb507d+706dP79+9fuXJl3759le9u2LDhjjvuGD169Jo1a3Jyco4fP658d9KkSWvXru3SpctXX3315JNPduzYUeqaE0J07dp1+/btCQkJhw4d+v3vf9+5c+cXXnjhVpcMk5YxkSaOXr58edKkSQaDYcGCBVu3bt27d+/169dv6WyXL18WQtx222239FPwrhkzZsjbn376qYol0YguXbosWbJky5YtoaGhx44d++qrr2o6UvpKWnVtn+bNmwshapmz3ahRI+mnbukmN2XtEzf7KPAEFVCDSGgdKy4ufuyxx1q3bn348OHVq1e/9tpr0sCS0hNPPFFYWJiTkzN9+vTS0tInn3xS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hLhx44bb/mvXrgkhmjZt2rhxY69cCAAAVfig0ezGO5fp3LmzEOLChQtu+6Xbzzt16uSVqwAA4Hs+azS78U5CSw8aO336tNv+48ePCyFiY2O9chUAAHzG941mN965alxcnNFotNlsNptNusNKsnfvXiHEqFGjvHIVAAB8QK1Gsxuvrfo5f/78V1999b333psxY4a0p6ys7I477nC5XMeOHWvVqpVXrgIAQMPJy8vr2bOnWo1mN15L6CtXrvTr1+/q1avZ2dmdOnWqqKiYMWPGmjVrlJkNAAA85M2nT546dWrGjBnffPPN3XffXVxc7HQ6X3/99SeffNJb5wcAIHB4M6ElZ86cOXbsWMuWLbt3785NVgAA1I33ExoAANSfd56cAQAAvIuEBgBAi0hoAAC0iIQGAECLSGgAALSIhAYAQItIaAAAtIiEBgBAi0hoAAC0iIQGAMBTJ0+efPvtt7du3Srvyc/Pf+211/Lz871+LRIa0K6LFy/+85//lF8eO3bs8OHDKpYHCGRlZWXPPPNMdHT03/72tw4dOsj727Vr98033/Tu3XvChAmnT5/24hVJaECLSkpKfvnLXxqNxn/84x/yztOnTw8aNKhfv347d+5UsWxAALpy5YrZbF6xYsXkyZP379/fp08f+a327dtv27Zt8eLFn3322YABA44ePeqti/LkDEBzfvrpp2HDhp0/f37z5s1ms1n51rlz5yZMmPDdd98tX7581qxZapUQCDTTpk378MMPTSbT7t27mzVrVssxd999d25ubnBwcP0vSkID2nL9+vV77rknPz9/5cqVTz/9dNUDbDabyWQ6f/58VlbWoEGDfF9CINDk5+f37t1bCLFmzZpf/vKXNR1WUFDQq1cvIcSHH374+OOP1/+69HID2pKampqfnx8REfHUU09Ve4DRaJw2bVplZeW8efN8XDYgMKWmpgohmjRpMnHiRHnnp59++thjjz333HPyntjYWJPJJIRYt26dV65LQgPa8sknnwghHn74YbmXTJqE8tBDD8nHPProo0KInTt3XrhwQZVCAgElNzdXCHH77be3aNFC3llYWPjRRx9lZmYqj+zevbsQQjnBsz5IaEBbrFarECI6Olq5Mz8/v6SkRH7ZqVMnIYTL5crLy/Nx8YAAJNW+22+/XbkzMjJSCNG5c2flTmmO98WLF69fv17/65LQgLZcvnxZCBERESHv6dKlixCia9eu8h753UuXLvm2dEAgqqysFEI0btxYubNHjx5CiJiYGOVO+RivzPEioQFtkaaJSjktueOOO1q2bCnNQJHI7zZv3tzHxQMCkMFgEEKcOXNGuTMmJiYoKCg2Nla502azCSHCwsKaNm1a/+t6YTo4AC/q3r273W4/cuSIvMflcjVp0iQ0NFTeI99w2a1bN2nD6XSmpqZ+9dVXV65cadWqVe/evefMmePLYgN+7J577tm1a1dRUdHp06flvu7i4mKXy/Xzzz/Lh7lcLmkEum/fvl65Lm1oQFvGjh0rhPj444+vXbsm7dm1a1dpaaly6RJpZmmPHj2k4Wqn0/nAAw/89a9/nT179gcffDB9+vSVK1eqUXbAPz322GNCiIqKivfee0/euWLFiujo6HXr1v3rX/+S9mzfvl0K7ClTpnjnwi4AWnLp0iXpS/rEiRMLCwuzs7Ojo6PXr1/frVu33//+9z/++GNKSoo0zfv//u//pB95//33hRD//Oc/5ZP89re/Van4gH+aNm2aECIkJOSNN97Yt2/fwoULmzdvXlhYeNddd91///2bN29euXJl27ZthRCxsbHXrl3zykVJaEBz8vPz5TUFQ0ND//CHP7hcroKCAulGDiFEWFjY0qVL5eMfeeSRli1bqldewP9dv3591qxZ8j2QHTp0+OKLL1wu1/Hjx/v16yc3eocPH37ixAlvXZQ1xQCN+umnny5cuHDnnXe2adNG2lNRUXHw4MGrV6/26tVLOUds0KBB58+fVw5dA2gIFy5cyM/Pb9asWVxcnHJqSEFBQUlJSVRUVFRUlBcvR0IDujd8+PCff/65uLhY7YIA8CZmigG6ZzKZjh8/rlzSBIAfIKEB3fvNb34TEhIyc+ZM5V3UdI8BekcvN+APtm7dmpSUdObMmR49egQHB7dt2zYtLa1Vq1ZqlwtA3ZHQgP84ffq0w+G4/fbbw8LC1C4LgPoioQEA0CLGoQEA0CISGgAALSKhAQDQIhIaAAAtIqEBANAiEhoAAC0ioQEA0CISGgAALSKhAQDQIhIaAAAtIqEBANAiEhoAAC0ioQEA0CISGgAALSKhAQDQIhIaAAAtIqEBANAiEhoAAC0ioQEA0CISGgAALSKhAQDQIhIaAAAtIqEBANAiEhoAAC36f7+SBcx6sZ4nAAAAAElFTkSuQmCC"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the same pass-band and stop-band specifications, a Chebyshev filter compared with a Butterworth filter requires",
     "options": [
      "A lower order",
      "A higher order",
      "The same order",
      "An infinite order"
     ],
     "answer": 0,
     "explanation": "By allowing ripple in the pass band (Type I) or the stop band (Type II), the Chebyshev filter has a sharper transition from pass band to stop band.<br>It therefore meets the same specifications with a lower order, i.e. with fewer components or coefficients.<br>Its poles lie on an ellipse, whereas those of a Butterworth filter lie on a circle."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The block diagram of a PCM transmitter is shown in the figure. The block marked X is the",
     "options": [
      "Modulator",
      "Quantizer",
      "Decoder",
      "Equalizer"
     ],
     "answer": 1,
     "explanation": "The three basic operations of PCM are sampling, quantizing and encoding.<br>The low-pass (anti-aliasing) filter band-limits the signal and the sampler converts it into a train of pulses.<br>The quantizer (block X) rounds each sample to the nearest of a finite number of levels, and the encoder converts each level into a binary code word.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAABKYAAACFCAIAAADuC2c6AAAACXBIWXMAAB7CAAAewgFu0HU+AAAgAElEQVR4nO3dZ1yT19sH8JMEBNkIsgRxM1QqjqoMQbCoDCcgrloHOBCqxbpnrVVrrXVr1ToKqHXUirQoVEVQUEFQREVU9pQ9ZAXyvDhP70/+jAgayPD3fZWcnCRXksPNfd1nsXg8HgEAAAAAAABpxBZ1AAAAAAAAANBekPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNSSEXUA0NFYLJaoQwBxwePxRB1C26D1AoWmC5JLslovmi4wJKvpQiPo5QMAAAAAAJBaSPkAAAAAAACkFgZ2frrQQf8pk+ixOmi6nzKJbroErfcThqYLkkvSWy8Q9PIBAAAAAABIMaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1ZEQdwIerr68/efIkvd2tW7fx48eLNh4AAAAAAABx044p38aNG/Pz87/44oupU6e2x+uz2ewBAwZERESsXLnS3t4eKR8AAAAAAAhWVVW1d+9e/hIWi6WgoKCvrz9y5EgdHZ1mn1VWVnb79u2YmJiCgoLq6moVFRV1dfXevXv379/f1NRUTk4uKSnpzz//ZOqPHj16+PDhLcWQmZnp7+/P3J06dWrfvn0/+pO1iMXj8drjdZOTk/v160cIMTY2fv78eXu8BfX06dOBAwfa29uHhYW137tIExaLRW+0008PEoE2A4lrAxIaNgiRhLYBHHhBQtuAhIYNwiWhB14B6uvr79279+jRo2XLlhFCZs2apaSklJeXd+fOnZKSEg8Pj0OHDqmoqDD1a2trN2/efODAAW1tbTc3NxMTE2Vl5YKCgpiYmPPnz5eUlBw5cmThwoWlpaX379+/dOnSr7/+SgixsLC4e/duSzEsXbr04MGDhJBFixZNnjx5xIgR/O8odO2V8m3atOnBgwc3b96sra2NiooaMWJEe7wLQcrXdiI5fGdlZYWGhjYqNDAwsLe377AYgJ+EHr4lNGwQIgltAzhvBgltAxIaNgiXhB543ys3N1dXV5cQkpyc3KdPH0JIVVXVrFmzLl++PHbs2JCQEFqturr6iy++iIyMXLFixfbt22Vk/meMZFVV1YwZM+zs7Hx8fGjJuXPnZs+ezeVyCSExMTFDhgxp+tYFBQWGhoa1tbVcLvfChQuurq7t+klJ+y3fEhgYuHTpUkdHR0LI6dOn2+ld2gP9hUC4OnXqVFtbe+fOnblz586dOzc8PLysrKxz586ijgsAAAAAgBBCOnfufODAARaLdf369bi4OFr47bffRkZGOjs779q1q1G+R59iY2NTW1vLX9itW7fPP/+cELJ///5m32jfvn0jRozQ1tZuhw/RvHZJ+aKiooqLix0cHGbPnk0IOXfuXE1NzXufVV1dXVhY2NKjtbW1FRUVbQqjvr4+Ly+voKBAwGWJysrKzMzMyspKQsitW7dsbGwCAgLa9C7QGl27dvXy8vL19aV3/fz8fH19LSwsRBsVAAAAAABDV1e3W7duhBCa8uXk5NBRmuvWrWvpKW5ubs7Ozo0KaaffuXPn3r592+ihioqKgwcPrlq1SriRC9YuKV9AQICbm5usrKyzs3OXLl1KSkquXLnSqE5oaKi9vb2xsbGPj09wcLCDg4OKioqmpmafPn1iY2P5azo7O3ft2rVPnz6DBw9WU1Pz9vZ+bwKZlZU1e/ZsTU1NOzu7wYMHa2lp+fn5vXv3jr/O1atXzc3Ne/bsOWXKFENDw65du9rZ2VlYWMyZM0coXwIAAAAAAEgWWVlZQkhdXR0h5K+//qqtrdXU1BQwSa1bt25GRkaNCt3d3bW1tWtqamjGyO/YsWPdu3d3cHAQduCCCD/l43K558+fnzFjBiGkU6dO7u7upLmxnV988cXBgweTkpKuXLny5s0bPz+/f/7556uvvnr9+vW8efP4az58+DAkJCQ9Pf3ly5fffvvtoUOHtm/fLiCAoqIiCwuLyMjI2NjYxMTE9PT0w4cP79u3z8nJqaGhgdYJDQ2dPHmynp5eenr6gwcP0tPTTUxMCCFjx44V4lcBAAAAAACSorq6OisrixBCZ/fdv3+fEDJgwIC2vk6nTp08PT0JIYcPH+afNVZXV7dnz56VK1cKLeLWEf4mDSEhIQoKClZWVvTu7Nmzjxw5cuPGjZycHDpFshFDQ0NmvqOtre0///zz5MmTiooKJSUlWrhw4UJm4qO7u/v69evDw8MFBLB9+/b09PSTJ0/26tWLlri6ugYHB586dercuXM0F92/f39DQ8OyZcvk5eUJIQoKCkuWLImIiDh58qStre3HfwkgFG/fvj1+/Hh0dHRxcbGamtrw4cM9PT21tLQIIdnZ2WfOnOGvPGvWLH19/aYvcuXKlRcvXtDb/fr1mzJlSrPvlZube+rUKXrbzc3t5MmTDx8+rK2tNTExWbRokZmZGVOTbgiZkJCQnZ1dUVGhqanp6Ojo4eHBzHEnhFy/fv3s2bOpqany8vIGBgZ2dnbTp0+nD3G53BMnTty8eTM3N1dFRaVXr14eHh4jR4784G8JAAAAAITi+PHjtbW1hoaG1tbWhJCcnBxCiKam5ge81OLFi3fs2JGVlXX58mXaB0YICQgI4HA4zN0OI/xePn9/f/7TXwsLiz59+tTX1//+++/vfS6HwzE0NCSE8E/q++6775jbysrKhJDi4mIBL3L58mVCiI2NDX8hXUjm0qVL9G5qaiohhA7VpfT09Agh6enp7w0SOkZkZGTfvn3PnDnj4eGxY8eOCRMmHD58uF+/fnfu3CGEdO3a1dLS8uTJk2vWrElKSrK3t2emwL59+zY4OJh5HQsLi6FDh+7cubOmpkZAZqWhoWFpafnjjz+uWbNm1qxZxcXFQ4YM6dKly9GjR4cMGXLx4kWmZlVVlaenZ21t7Zw5c1auXFlSUjJjxgz+Vrp69WpHR8c+ffps3bp10aJFaWlpR48epQ9xuVxbW9sNGzaMHz9+27Ztbm5u//zzz/Xr14X71QEAAABAK+Xm5qalpUVHR69cuXL58uVqampnz57t1KkTIYSu90G7iNpKT0+P9jTs27ePlvB4vF27dvn5+XE4HOGF3ypC7uUrLy+/evXqggULDhw4wBR269bt1atXp0+fbk0nZrPrwObk5KSlpRUXF+fl5Ql+enV19Zs3bwghjTp8evbsSQhhdgikyXpRURFTgSaZ6urq740QOkBZWZmbm1tdXd3Nmzdp57CFhYWlpaWZmZm7u/vLly9VVFSsra3nzZu3evXqvLy8YcOGMc89dOjQ5s2bX758SXe01NLS0tHRqa2t9fPzY7qOm5KVlbW2tlZQUCguLj579myPHj1o+fnz5z08PObPn29ra8tc4+nfv//hw4fpbWNjYz09vb17927atIkQUlBQ8NNPPzk5Oa1fv55WsLS0nDlzJr0dFBR09+7d3bt3f/XVV4QQKysrVVVVZkkoAAAAAOhgEyZM4HA48vLy3bt3X7169ZIlS5iRiaqqquS/xO8D+Pj4/PHHH3fv3o2LizM3Nw8KCsrLy2s0ha1jCLmX79KlS2pqamVlZTF8aPb17Nmzhw8ftvUFnz59OmzYMGNj43379t2+ffvp06eC69NVPdlsNp15yVBQUCCElJeX07uTJk0ifJ1+hBDajdPx3azQrHPnzuXm5o4bN45/MLCJiYm9vX1eXl5gYCAtmTlzJpvNDg0NLSgoYKrR/mT+YZ8XL150cXERkO8JMG3atCFDhpSVlZ09e5aWKCgoXL16lamgq6srLy9fXFxcUlJCCElPT6+vr+cftN21a1emkzAlJYX870YgLi4uK1as+IDAAAAAAODjPXjw4O3btxkZGXfv3t26dSv/ySedJkaHB34AKyurQYMGkf86+nbu3Onj40Ozkg4m5JTP399/8eLFp/6Xv78//bTMXKlW4vF4U6ZMSUhIiI+PDwwM3Llz53tPjhUVFQkhDQ0NjbbXq6qqYh4lhHh7e8+dO/eXX35xdnZeuXLlF198ERQUtH37dg8PjzZFCO2Ejt4cOHBgo3I6qzMyMpLe1dfXHz16NN3FkpZERkbSUdf+/v5MX/GFCxfoHM4PQwcJR0dH07tsNpuZJkrR3nna5AwNDTkczj///LNhwwaaBBJCVFRU6A06FfiHH374/fff6UpQbDb7w3JRAAAAAGhX9vb2hJCnT5+WlZW1VKehoYGefDaL2a3h8uXL8fHxS5cubY8430uYKV92dvbt27ebzZpoYSs36GNkZGQkJyf379+fDstsjc6dOxsYGBBC6GI7jLS0NEJIv3796F0Oh6OlpeXp6enr6zt48OCNGzemp6evXr269bFBu8rIyCCEaGhoNCrv2rUrISQzM5MpoXs/Mv1+Z86cWblypb6+fmpqKs0bnz17lpOTM27cOFohNDR0QBOvXr0SEAyd58n/xxwfH79z584lS5Z4eHhMnjy5urqaeUhDQ2PXrl2EkO+//15XV9fV1ZV/qp6zs/OkSZNKS0u//PJLPT09b2/vxMTEtn89AAAAANDunJycevXqVVdX5+/v31Kd58+fL168uKVHZ8yYoaGhUV1dPXv27Pnz5zc9ue0Ywkz5zp49a25uTidQNUJTvqKioqCgoNa/IJ3XRztDWm/ChAmEkLt37/IXhoWFEUJcXFzo3cOHD+/cuXPt2rUODg4eHh7W1tZqamptehdoV/RHbzq3lY7Xra2tZUqmTp2qoKBw9+7d9PT06urqCxcuzJkzh+aBdGznhQsX3Nzc6BxcQkhpaWliE/w5W1M0jPr6enp31apV5ubmUVFRDg4Ofn5+W7dulZOT46+/fPny0NDQiRMn8ni8S5cujRs3bu7cufQhNpt94cKF48ePjxgxorCw8NChQ+bm5seOHfvwbwoAAAAA2oeMjMyvv/7K4XBo/1CzdeLi4pjzzKbk5eUXLFhACKmpqfnmm2/aK9D3EWbK5+/vz6xE34ihoSHdwbBNYzu7deumpaWVkJBw9uzZt2/fxsXF7dmz573PWrt2rYaGxrZt25hlP+/du3fy5EkzM7Mvv/ySltDMc9iwYVZWVra2tra2tnZ2djNnzvztt9+YM3voYIWFhWvXrqW36To6TSfL0l51/lV2lJSUJk+ezOPxzp49e+XKlc8++6xHjx50cZSLFy9WVVU1GtU5efLk8iZMTU0FBEbHZ9KrMklJST/++KOhoeHFixcnTZo0bNiwAQMG8G/PQI0ZM+bKlStv377dtWuXnJzcqVOnmOl/MjIy8+fPj4qKSk1NnT9/fl1dnY+PT35+/gd8YwAAYmX16tWsltHh8SUlJU0fGjp0qKhjBwBonr29/fnz52tqakaNGtVolfWGhoYbN27s2LGj0RoijSxZsoTD4UybNo1ZHVAEeMKwbt06etKsp6c3ZsyY2NhY/kf37t07fPhwOo+OzWYPGDBg0aJFoaGhdL8LJSUld3f3tLS0tLQ0d3d3Ws3W1vbmzZs8Hu/ChQvMHMfevXtfu3ZNU1NTQUFh2rRp2dnZXl5edKlGFRWViRMn/vHHH/QdExMTbWxs1NXVHR0dra2tO3fuPH369IKCAiakN2/eMHv9NeLp6SmU70RsCfenbxNmacqEhISmjwYFBTk6OtLba9asIYQsXry4UR26xtHq1av5C0NCQgghn3322fjx40+cOEEL6SWGjRs36uvrNzQ0tDJCum9HSkoKf+G0adMIId999x2Pxzt//jwhZMKECfwVaKN9+/Ytj8erqqoqLS3lf3TLli2EkDVr1vB4vMLCwrq6Ov5HR48eTQi5fv16KyMUFlG1gY8koWGDEEloGxDhgbcjFRYWhoaGbtu2jf9CmLa2dmBgYExMTE1NDY/Ha2hoePz48R9//EFPfaZNm3b58uU3b96IOvZ2J6FtQELDBuGSyjYwe/ZsusICIcTAwMDW1pY5h2xWenr6119/ra+vr6+vP27cuClTptBcQ1lZ2dbW9syZMzwe78GDB3Z2dl27dqX5zowZM5inT5kyJT4+nrnr7u7ev39/NptNCNHS0rK3t2+UPQmdBPx+ZWVlsbGxycnJbX1iXl7egwcP4uLiKioqGj2UkJDQt2/fiIiIt//Jz88PDQ1VUVGRlZWtra0VUuwdoa6urukHFEBsU761a9e6u7vz1+zXrx9/tlZbW0tTskZ/FVwul66tpKSkVFZWRguPHDlCCOFwOCtWrGh9hE1TvsrKyi5durDZ7KSkJB6Pd+3aNUKItbU1/7P4U76HDx8uWrSI/1E6z3Dz5s08Hm/Xrl3nzp3jf9TLy4sQcvv27dYHKRRicvhulF2/l5iELUHy8vLO/ufWrVuiDkcIxKQNVFRUNLp8I9indt7s6enJfy210XGPx+PRAe3W1tZt+holmpi0AQk6Z5Boly9fZo699fX1og7nY4lJG2jrOUM7ycrKiouLu3///osXL3Jzc1vfryBaQt6Xrz0oKysPHjz4A56opaWlpaXVtLyqqmr8+PGTJ0+2srLiLx8zZsyIESNu3LhRU1MjuH9WrGRmZvbs2XP69One3t6WlpaiDqdVqqqq6HYahJD6+vrKysq8vLywsLABAwbQwkGDBnl6eh47dmzHjh20x6++vn7FihVZWVleXl6N2gOHw5kxY8bu3bsnTJigrKxMCz08PJYtW1ZdXf0xa3VyudylS5cWFRWtWLGCrv1jbm7eqVOnyMjI06dPjxo1KjMz8+rVq42mm549e/bLL7+k277X1NT4+/tzOJzJkyfTR3ft2mVhYUEXGcrNzf3777/19fVpn+QnqGfPnmZmZqtWrZo4cSKzoK5kKSkpCQ0NTUpKqqysVFJS0tTUNDY2HjhwYJcuXUQdGiGEyMvLy8nJBQcHnzhxwt7e3tbWVtQRSYm//vrLz89v8eLFixcvpstKAb9du3YFBwdnZ2fTu76+vmPGjGEWLXj48OHSpUv19PQuXLggIyMB5yHSRBLPGaisrKzQ0ND3VqMzO0ROXV09ISHB19eXEDJp0qQP28gbGhGTcwY9PT26sJ+EEXXOKQIxMTGEkJ9//rlR+bt373R1dYcOHSqSqD4Y3eqN0tHR2b9/v+ALeCL56ePj4y0tLd+7072vry/zFC6Xu2nTJlVV1V69eo0ePVpXV7dLly5bt25t9mrZ48ePSZPhkdOmTTM2Nm5TnLSXT09Pb/DgwXZ2drq6umpqatu2beO/hPPLL78w5ygGBgaBgYF0cObIkSOvXr2anJzco0cPFovVr18/GxsbLS2tbt26MUOO//jjjy5dusjJyQ0aNMjCwkJBQWHo0KGPHz9uU5BCISZ//o1+/SdPnrSmfsfE1ho//PBD586d+/bt6+3tvWnTpvnz5/fu3ZsQYmNjI+rQ/gedvWxvby/qQIRATNpAQEAA03THjBkTGRkpuLfqE/yfe+XKFf4/8FmzZtHy/Px8AwODTp063bt3T7QRdjAxaQMScc7QrPz8/KNHjzLLoY0YMcLe3t7e3n706NHW1taDBw+m/8FFHeb/oKFWVVWJOpCPJSZtoK3nDMBP9L9fx6uoqNDW1h44cGBaWhpT+PDhQ3t7e3V19fYeSit0/IdvxvTp0yMjI5utLz6H79aoq6tLSEiIjIx89uyZ4KERd+7caVQhMzPzxYsXbXo7+g/j9evX8fHxERERT548afY0rrCwMDo6+vnz5y315hcUFDx+/DgyMjIpKalRVA0NDZmZmTExMffu3cvMzGxTeEIkJm2gadM1MzMLCAho6RRETMKm6G4c3t7e/D8xl8tdtmwZUr72IyZtgD/lY86et2zZkp+f32x9yTrwCoubmxv/VxQcHMzlcu3s7Aghhw4dEnV0HU1M2oCknzMImCFCt+MSSVQtoaEi5RNuGK0/ZwB+ov/9ROLFixdTp05VVVXt3r27sbGxmppar169fHx8MjIyRB1amzV7+GZOQZpewBO3w7dYoSlfamqqqANpd2LSBlpquqSFC3hiEjalra1NCOFfF4qKiIhAytd+xKQNNE35GM12+n2aB97c3Fz+Ec4GBgZLliwhhMydO1fUoYmAmLQBST9nEJDyNTQ0dO7cWSRRtYSGipRPuGG0/pwB+AlzkwYJYmRkdPHixZKSkri4uNu3b+fl5b1+/Xrfvn36+vqiDk2YcnNzfXx8lJSUZsyY0WijQhCAJ/CwAh1j3759ZmZmn332WWBgYNPtOkSuvLw8Ly+P/LdXJL+hQ4euXr1aFEGBWAgLC7OysjIwMPjuu+9SU1NFHY4oaWtr//zzz8zdjIyMQ4cODRky5NChQyKMCloi6ecMLBZr06ZNoo7ifzTdXhjaiZifM4iDT33atJgssdDe6JpROjo669atE3UsAG3w5MmTmTNnEkJ8fX3pTqZiQlFRsVOnTrW1tWvWrDlw4AD/kvTy8vLjxo3jrxwfHx8cHJyUlFRUVMRms/v3779o0SJDQ0NCSHZ29pkzZ2g1Ly+v0tLSkydPRkdHs9lsJyenxYsXs9nsW7duBQcHP3nyREVFZdq0aXTXEELIxYsXX716RQgZPnx4fn5+UFBQenq6urr62LFjPT09W7MGVXJy8pEjR548ecLlcvv16zd//vzPP/+cEJKenk5XmiWEeHt7KygoXL58+eLFi/PmzRs7dqwQvr5PQG5u7qZNmzZt2mRmZrZ9+3ZRhyMyc+bMCQwMvHHjBlOydu1aLGUh5iT3nGHVqlX0RkFBwfHjx+ntJUuWFBUVnT59+t69e/Ly8hMmTJg/f36jJz548CAwMPD58+dVVVXKysr6+vqWlpbMZs6EkJCQkEuXLtHdRHr16jV58mQnJ6dGL5KXl3fs2LH79++XlJQoKSn16NGDw+E02u25vr7e398/ODg4NzdXTU3N3t7e09OT7kYWGRkZGRlJCFFXV1+4cGFpaenp06dDQkJOnz6NNaJaqdE5w8CBA0UdkTgRdTcjfCwBgzTw07deTk7OgQMH6IKfK1asOHfunBSMxBBATNrAhzVdMRm17+rqSuOxs7MLDQ0VsEyzn5+fkZHRoUOHwsPDjx8/rqCgoKWlRSd91dbW3r17l64Ha2VlZWxsbGNjM2jQIPrKjo6ORkZGRkZGo0ePNjY2poWXLl2iL5uRkbF06VJCiJaWlpub27fffrts2bKePXsSQkaOHFlZWckE0OzAzr/++qtTp07Dhw+/du3a1atXhw0bxmazf//9dx6PV1NTExERQV9q//79ffv2pW9NHxUtMWm6AgZ2CibqwEUgJSWFf209ExOT6upqUQclAmLSBiT9nKHZgZ25ublfffUVf7W6urp79+7Rg9j48eOtra2nTp06evRoennul19+4a/8zTffEEJcXFyuXbt2586d33777fPPPx8yZAh9lMvluru7s1is5cuX3759+8aNGzQVdHV15R+/fefOHVVVVS0trYMHD965c+fff//9/fffaajM6URVVdXo0aNlZWW3bdsWHh7+/fffs9nsQYMG0X9qxcXFf/75JyFEU1Nz//79zIp34jDnSEzaQFsbLWb68RP97yfRmJ0GJBEdtf/p7IkkWEZGxoX/xX/GLH1E3fo+lq+vb0vrZHSYvLw8OvmT6t69+7p165rdNcjPz+/ChQvMXboZ4969e5kSulR6aGgoU3Lw4EFCiK6uLv+lBzoPauLEiUwJ3dxszpw5TEllZeWQIUMIIWvXrmUKm6Z8hYWFampqCgoKhYWFtCQ/P19OTk5FRYX570hfZ9GiRdHR0SUlJQsWLBCflE9ymZmZtbROhhQbNWoU/5ewfv16UUckAqJqcsIiJucMzaZ8f//9d7MzqOlBLCIiginZt28fIcTU1JQpoZ2BY8eO5b9sFx0dzaR8P/74IyFk+fLl/K9M93/asWMHvVtSUqKtrc1msx89esRfjYbKHMY3bNhACFm9ejVTYfny5YSQ7777jt4tLy8nhLBYrH379j179qyiosLY2Fh8Uj7JJQ7nDCKHlO9jiboZfzgBi8uB1BN16/so4jNLu6CgwMvLS05OjomNzWb7+fk16iLOyMjgL9mxYwch5Ouvv2ZKaMrHv1U6/cfPZrP5T7Bu3bpFCDE3N2dKmqZ8vP8SPE1NTWYp0aYpH51MNW3aNP4n0s0kr169Su82OlvKz8/nX+VYVDq8uQlZcHCwyE+aO9gPP/xACOHff09WVlYkm9OIluganXCIyTkDk/Lp6ekZ/kdDQ6OVKV9OTg4hREFBgSnp1asXIeTff//lfyKXy/X09OTxeA0NDXQHtkb/dKKiogghurq6NFE8cOAAIWTs2LGNAqChMsd/uujX8+fPmQrXr18nhAwePJjepUd+DofDVEhMTHz37l3rv5920uHNTZjE55xBtD7R5VuESNS/4IcP0ti4cSNGh3/iRN142/ZfxMzMjN7Yu3evmAzQ19DQOHr0aFZW1r59++gsuIaGht27d0+dOpW/mr6+Pv/kJTqhn8vlCnhlJSUl+mr81WhhbW2t4KhsbGwIIQUFBa9fv26pTnR0NCGEnuswmE1Kmn1K165du3fvLvitO4yoW+6HD+x0dHT8pDYfDwsLW79+fZ8+fcLDwzt16kQL6+rq5s+f32iO06dDtE1Xas4Zdu3ade4/dGRma9CjaE1NDb375s2bN2/esFgsesGLweFwfv31V0LI63IDho4AABgGSURBVNevs7OzORyOiYkJfwVzc3MWi5WTk0MPmLdv3yaEWFlZCXjrlJQUuugX/4FX8FGXEGJqatq5c+dWfrr2Jtqmy2v7OQMd1Sk+5wyiJc3/eB4+fEh36CaEuLi40IsrnywdHZ3FixcvXrxYS0tL1LEAtA0zD5t/lRTxoaGh4ePj4+Pjc+/ePW9v7/j4+L///vv69evMSieVlZVXr1599OjR27dvKyoqnj9/3q7xKCsrKykpVVRU5OTkMNPwGsnOziaEnD9//t69e0whDQxrnQkRXbvFwcGhNavpSJ+0tDQPD4/OnTv/+eefAwYMWLduHbOgYkxMzJ49e1asWCHaCKEl4n/OYGZmNmDAAHpbRUWFf4mg1qNb+amqqraUVmVkZNAKja7U0GHwpaWlmZmZffr0oWvzCl71nR512Wy2g4MDU1hVVUVw1BU2rN3SrA5K+cLDwy9cuLB27VraP94xDAwM3r59u3HjxtjY2IiIiE825RszZszmzZuHDx/+SV1aBilgZma2atWqiRMn8q/9IM4sLCxu3rw5bNiw169f37x5k6Z8r169Gj169Lt379atW+fi4qKiohIQEPDs2bN2jYR2JAroRaGdhxMnTnR3d2/0kIGBQbvG9onYsmXLl19+2aNHD1EHIjLV1dVTp04tLCw8f/48PTVfs2bNxYsXExISaIWNGzdOnjy5d+/eIg0TGpPEcwZjY+OjR49+wBPr6uqIwK0UBFSg13HosAuauTH92M2iR11FRUU6tp+feF7NlDgSd87QwTro79nHxychIUFOTm737t0d846EEB0dHUdHx99++y02NrbD3lR8MJfoxGokBkBriP8lOi6Xe+3atUmTJjUqV1dXd3Nz27FjB7O204YNGzIzM48dO8ZsMhEWFtausdXX19N319DQaKmOiooKIaRLly4jRoxo12A+NUy3ngSdLreTxYsXx8bGrlixgrmsICsre+LEiZEjR9KLEVVVVZ6enjdv3hRpmPD/JPqcgc1mGxkZ0dthYWH29vatTKLoTl1lZWVcLrfZv1m6bGazvXB03h2tQMeLlpWVCXgvetStqqrCUVfoxP+cQRx00Fy++fPnm5mZNZrfAu1kzJgxkZGRGRkZ4jbyHkAwCRp5X11dvXDhwmYfopd7mb4yOrycriLQMZKTk+vr6+Xl5Zl9HZqiDyUmJnZYVFJvy5YtKSkpjx8//tRm6zXr8OHDp06dsrOza9ShMWzYsGXLljF3b926xWyeBqIiTecM9fX1rq6ure8069+/v6ysbF1dXXx8fEsVZGRk3r17l5+fz1+ekZFRU1PD4XBMTU0JIXSjnadPnwp4r379+rHZbC6Xm5SU1MrwQDDxOWd49eoVnagpdMXFxcIaFtRBKd/XX3/9+PFjCwuL1lQWvKoBtERHR4cuqBUaGmppaSn15xz19fUBAQG+vr7r16+nu5c2xczt/uOPPzo4PGgTuqDW48ePZ8yYISlDMvLz85suhFBXVxcWFsZisVxcXGgJ/TjFxcUdFtiVK1cIIa6urgJGGY0fP54Qcu3aNbp+HXwwMzMzugjnxo0bP+VhnPyio6OXLVvWvXv38+fPNx0Rt3XrVv7BnCtWrKBznKCDSeU5Q3x8PJvdhjPbzp07T5w4kRDy888/N1tBQUGBbrneaHQGXQbZycmJHuHpEfXixYsC9u5SVFS0trYmhNCFYeBjiNs5w8yZM+kirkK3fft2YTUYIad8PB4vNze3pKSk9U+prKzMzMyknea3bt2ysbFpaSW0/Px8AUvVlZeXf7LLf0nTJbpW4nK5Tk5Oe/bs6dmz5/Xr18+dO0fLAwICDh8+zCzrpK6unpmZOX36dLqFDogb8blE92HGjRt39epV5ipVYWHhvHnzEhMT/fz8+vfvTwuHDx9OCNmyZUtiYmJiYqK/vz/TXNtDXFzcjh07unTpsm3bNgHVbG1tHRwcKioq7O3t//7774KCguLi4uTk5OvXrzc0NLRfeNIE3XqN1NXVRUdHHz161NXVtba2dvTo0TExMbm5ufx10tLS/v33X/5O79LS0hkzZgQGBgruIQEhko5zhsLCwtz/ZGdnp6amJiQkBAYG0vGTrbdr1y4NDY2zZ89OmzYtKiqqpKSktLQ0NTU1KCiourqaELJz505lZeUNGzbQpVwIIYmJiVu2bFFWVqZb9hFCXF1dP/vss7y8PBcXl0ePHpWXl6enpzc91G/dupXD4ezZs2fVqlUvX74sLy/Pzs6OiYlB42+l9jtnKCoqys3N/bA+p7CwsAcPHgioUFhYSIcBt1VxcfGRI0c+4InNE9bCqWVlZV5eXmpqaqamplpaWioqKj/99BN9yNvbe+jQoUZGRr/88gv/U/76669BgwZ17dp12LBhGhoampqahG+Hynnz5g0cONDIyCg8PHzdunV0HVsZGRlvb2/+7TKvXr1qYmKiqqpqYmKirq4+aNCgmzdv8r8LHU3KvyvLJ07oP71I0InaDx8+5PF4N2/e9Pb25vF4zMCM4OBgpmbTXW6A918zEHUUbSY+YdfV1S1fvtzExITFYqmqqg4bNszU1FROTq53795Hjx7lr5mdnf3ZZ5/RyDkcjru7+8WLFwkhmpqaHh4eqampzs7OdLE4Y2PjefPm8Xi8AwcOMIt9jxw58scff+TxeL6+vjSNlJOTGzduHN3WjO7L17lzZyMjI2tr6+HDh3M4nFGjRiUmJtJ3T05OdnNzo50qioqK9vb2+/fvpw9VVFR4eXnx7x6hoaHx9ddf19fXJycnOzk50YeMjIw8PDyysrI69Pttmfi0gTaRjgOvYMyGafwa7f1Ir4A0S05OTlSRdwwJbQPiE3Z8fLylpSWdOyfAwIEDeTxeTk6Oi4sLPYiZmprSvc4DAwOZ4WajR4+Oioqir/zy5UtnZ2f+HmllZeUFCxbU1NTQCnFxcZaWlvLy8lZWVp9//rmMjIyNjU2jvSVzcnIcHR2ZMaXKysrr1q2jPf/W1tbMvn8hISF0LCjFYrEsLCwiIyN5PF5QUBDdo5UQMnLkyCVLlnTYd/teYtIGhK6mpmbdunW6uro9evQwNjZWVFR0dXVNSUmhjx48eHDkyJFGRkbr16+nJUFBQY6OjiYmJkZGRjU1NQ0NDd98842uri4hpFu3bkZGRlOnTn3z5o2zs7ORkZG9vf3ChQvpfFFCyIgRI2JiYujr3Lp1y8HBwcjIyMHBgZa8fPnSzc2NJj40Zzl+/Djdm0pdXd3IyMjIyKiysvJjPqzQfr/Zs2erq6szX9PWrVv9/PyYRw8fPkwIWbduHVNy48YNNpvt6OhId6isrKyk/d38mxFPmzaNEDJnzpzz58/fvn37zJkzOjo6hJDLly8zdfbv3z99+nT6LRQUFOjo6KipqRUXFzMVkPI1Ij6H749Bdx4rLS3l8XgNDQ2FhYU8Hq+goEBfX19dXf3Vq1dMzZZSvsrKytra2o6MWaxIaBsQw7CrqqpSU1MfPHgQFRWVnp7ebB0ul/v8+fPo6Gj+Q5NQ0JRv0aJFKSkp0dHRUVFROTk5bXqFqqqq+Pj4yMjIpKQkZut2cSaGbaA1pOPACx9DQtuAhIb9AcrKymJjY6OjozMyMpo9GObm5kZHRz948KCgoKClF8nLy4uKioqNja2urhbwXunp6VFRUQ8ePBD6P4V2Iq1twMXFpVOnTv/88w+9m5iYqKenp62tnZ2dTUv+/PNPQsj8+fP5n2VoaEgIoflLSkoKzVaOHj2akpLCPJGm/UFBQa9fv05LS9u7d6+srKyysjJzgkqne/Tu3Zv/lefMmUMIofHk5OTs2bOHEDJ37tyUlJSUlBT+Hq8PIJyxKDwe76+//vr888+ZmQw+Pj6CV6Xbv39/Q0PDsmXL6DUYBQWFJUuWREREnDx50tbWlr/mrFmzxowZQ2+Xlpb6+PjcvXt38uTJtKRXr15Dhw5VUFAghGhoaNjZ2QUGBj5+/JimBCCt6DLf9HdnsVj0IoqGhgb9kxC8UDI1ZsyY7777jmlaAB9GXl7e0NCQ/gNoCYfDEbCSyserrq7u0aPHh00kk5eXZzohAQA+WcrKyoMHDxZQQVtb+73bfWlpabVmJ0MDAwNshyNywcHBQUFBc+bMGTduHC0xNTX94Ycfvvrqq02bNrVyBl2PHj3oeq1aWlqN/gsrKCg4OzvT276+vkVFRVu2bNmyZcuZM2da88o6Ojp0/KOKiopQJooLZy4fi8Wqra29f/8+s6qMqqqq4PU56baVdLgmRbfsS09PF/AsOjypsLCQKXF0dORf7lZZWZl07EoJIBItzReVkZFpTb4XHh7eThNtAToej+9KPAAAALzX5cuXCSGNuogcHR2Zh4Rr5syZhJBr164J/ZVbSWgzzhcsWHDgwAFzc3N3d/eZM2c6ODgIXjSJZq5FRUVMCU3kBI/SpoOkG53f1NXVPX/+vKCgoLKysukCeiBlnj9/Hh4eTleY+PHHH2kz+/rrr5OTk//++29aZ8aMGd27d2/26Q0NDdHR0atXryaEnDt3LiYmRkVFZcmSJfTRkpKSI0eOREZGlpeX6+npTZkyhVnumVlq3MXFpX///vfu3Ttz5kyvXr1WrlzZzp8YAAAAAISJblOkr6/PX9i1a1dFRcXCwsL8/PzWdNi2Xu/evWVkZIqLiwsKCmgS1MGEtmLnnj17Vq9eraio6O/vP378eGNjY8EboNMtjC9dusSU0CUNmD1bW2njxo3q6upeXl6XLl26f/8+fw4JUunUqVOvXr2itwsLCwsKCuio+t69e1tYWJw8eXLNmjVv3rxp6ekpKSmXL1/OzMwkhJSVlRUUFDBt5vXr1wMHDty7d6+7u/vGjRtlZGTc3d2ZvdccHR3v3bu3Zs2aU6dOOTg4WFpaHj169OXLl+38cQFaFBISEhwcTAiJi4s7dOgQ3QAQAAAA3ovuqMG/hhlFJw192BqbArDZbPpedJOCjie0Xj4ZGZnt27dv3rw5JCRkz5494eHhzs7OL1++pCMtm/L29o6Pj//ll1+Sk5NNTU3j4uLu37+/fft2Dw+P1r9pQEDA1q1bvby86PqNhJCCgoKYmBghfB4QVzt37iSE7N69m97mXxt91KhRXbt2FZyG9e7d+6effoqJicnMzPTy8uKfyzd37tzMzMyQkJCxY8cSQuzs7J49e3bs2LHZs2dbW1ubmZnRvVZjY2NXrlz5+++/h4WF3bp1q50+JsB7sdnsmTNn0rEihJC6ujrRxgMAACAp6IZ+NTU1jcqrqqqYR4WIx+PRbT9ayozam5C3EpKTk5s4ceKECRPGjx9//fr12NjYRmuxMDgcjpaWlqenp6ura1FRkYuLy8CBA9XU1Nr0dv/++y8hhJkcCfDBnj9/HhERoaur6+DgQEtYLNbYsWMfPXp05coVupwsZWdnR2f6Tp8+nX+pZYAOxrRVAAAAaBMjI6MHDx5kZWXxFxYXF1dUVKiqqr53qZ62Sk9P53K52trazLYNHUxoAztdXV2Z2ywWi54iC7jqfPjw4Z07d65du9bBwcHDw8Pa2rqt+R75b2ofrm3Dx4uOjiaE9OjRg9lUh/y3vNDr16+bfQqbzTY3N++Y8AAAAABAWCZMmEAIuXv3Ln9haGgoIcTJyYmeDaqqqhJC8vPzBbwOXVSivr5e8Ntdv36dEDJlyhR6V0lJicPhFBQU0MUpPuaVW0lovXxXr169f/8+3WW1rq4uJCREXV2dfy3NRoKCggghw4YNMzIyomPz2Gy2rq6uvb39nDlz+DfEFICecO/du3fIkCGEkJiYmMjISKF8HPjUZGdnE0KSkpL4+6VzcnKI6EZdAwAAAEB7mDJlipWVVUBAwMKFC2kekZeXt2HDBmVl5c2bN9M6pqamsrKyISEhAQEBI0eOfPfuXVJSUllZGf/r0O6Ba9euTZo06d27d3Jyck2Xjs/IyPj+++81NTU3bNhAS2RkZExNTRMSElavXu3p6VlfX5+enp6UlNT0lW/fvl1aWtq5c+eampqPGhT6MZv68evfvz+HwxkyZIiTk5O+vv7gwYPv3r3L4/GSk5Nnz55NN1fQ19f38PB4+PAhj8d78+YN/X6b8vT05PF4CxYs0NDQIISYm5vv37+fx+Pt379/0KBBhBAtLa1FixbxeLx3794xi6vKysrOnTv3hx9+IISYmZmdOHHi2rVrU6ZMof2ngwYNWrBgQXl5ubA+r+QS+k8vEvQj1NXVNSq3tLQkhNy6dYspaXYrdtpsQkNDmRL6521jYxPVxLNnz2gdPz8/QsjWrVvb61N1IAltAxIaNgiRhLYB6TjwwseQ0DYgoWGDcElrGygtLZ0zZ46ioqKtre24ceOUlZUtLCzi4uL46+zatYvpiBo8ePCvv/5KN9odN24czXRSU1N1dXUJIWw2u1u3bhkZGTwej555mpmZffHFF+PGjVNSUrK0tExMTOR/5X///ZfZp0BfX3/z5s3Tp0+nOcuJEyd4PB6Xy6WjJlkslpKSUlBQ0Md8WBZPeBs6lZeXZ2VlVVZWduvWTUdHR3Dlp0+fTpky5bfffmN2KObxeI8fP546dWpVVVVlZaWsrGxr3pTH471586akpKRfv36imhApWZiBi0L86TseM6aXf/kWQoiVldXdu3dv3brFdNZVVFQoKytzOBwul8tUs7W1DQ8PDw0NZZZv2bNnzzfffGNvbx8WFtbSm65YsWL37t1bt25dv3690D9RB2t2vxPxJ6FhgxBJaBuQjgMvfAwJbQMSGjYIl4QeeFupsrLy5cuX9fX13bt3b3ZjhsLCwpSUFAMDg5Ym+NHeP3V1dUNDQ/pdsVisXr163b9/PyMjo66uzsDAgKaFTZ9Il7qkfWNN1dfXv3jxgsPh9OzZU05O7iM+pVCXb1FWVmbyN8GqqqrGjx8/efJkKysr/vIxY8aMGDHixo0bNTU1rUz5WCxWS18TQOvRpvvs2TNRBwIAAAAAHURRUVHw0gwaGhp04GFLFBQUmr7Cu3fvNDU1BW/Bp6CgQAcwtoTD4fTv319AhdYT2vItbfLs2bPMzMyePXs2Kq+qqkpISBg6dKiSkpJIAoNPBO2jr62tZUpGjRqlqKiYk5NDZ5kCAAAAAHwYcesUFU3KZ2xsrK2tffLkyfT0dKYwJibGxcWlurqa2WQPoJ0YGhoSQgICAoqLi7Ozs8vKyhQVFdeuXUsImTVr1rFjx7KyssrLy9PT0yMiIugiLgAAAAAAkkg0KZ+iomJ4eHi/fv3MzMwMDQ1NTEzU1dWnTZtmamr65MmTwYMHiyQqkAh79uwZMGAAvd23b18nJ6fg4GBCyN69e+3t7R89ekQIWbhwoYeHR1pa2ldffWVnZ0cIqa+vt7CwWLx4MX2ir6+vurp6YGBgly5dzM3N6TYMa9eu3b17t5ycnJeXl76+voqKSr9+/fbu3Uuv00yfPv3MmTOEkIMHD06cOPH27dsi+PAAAAAAIK4ePXpEd2IoKiqaMGHCTz/9JOqI/p8wl2/5MEVFRXV1derq6k2XNIX2gKnYVFlZ2YsXLzQ0NHr27El3PqEaGhpevnxZWFiorKxsZGT0kZNlxZaETsWW0LBBiCS0DeDACxLaBiQ0bBAuCT3wikRDQwP/vCE2my0mCY7oUz7oYDh8A5HYw7eEhg1CJKFtAAdekNA2IKFhg3BJ6IEX+IlmYCcAAAAAAAB0AKR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILaR8AAAAAAAAUgspHwAAAAAAgNRCygcAAAAAACC1kPIBAAAAAABILRlRBwAiw2KxRB0CwIdA0wXJhdYLEgpNF0CioZcPAAAAAABAaiHlAwAAAAAAkFosHo8n6hgAAAAAAACgXaCXDwAAAAAAQGoh5QMAAAAAAJBaSPkAAAAAAACkFlI+AAAAAAAAqYWUDwAAAAAAQGoh5QMAAAAAAJBaSPkAAAAAAACkFlI+AAAAAAAAqYWUDwAAAAAAQGoh5QMAAAAAAJBaSPkAAAAAAACkFlI+AAAAAAAAqYWUDwAAAAAAQGoh5QMAAAAAAJBaSPkAAAAAAACkFlI+AAAAAAAAqYWUDwAAAAAAQGoh5QMAAAAAAJBaSPkAAAAAAACk1v8BNYSjUkyDssoAAAAASUVORK5CYII="
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Companding is used in PCM systems to",
     "options": [
      "Reduce the sampling rate",
      "Increase the bandwidth",
      "Eliminate the need for synchronisation",
      "Improve the signal-to-quantization-noise ratio of weak signals"
     ],
     "answer": 3,
     "explanation": "With uniform quantization the quantization noise is the same for all signal levels, so weak signals have a poor signal-to-noise ratio.<br>In companding the signal is compressed before quantization at the transmitter (weak signals are amplified more) and expanded at the receiver, which is equivalent to non-uniform quantization.<br>The μ-law (North America, Japan) and the A-law (Europe, India) are the standard compression characteristics."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The signal-to-quantization-noise ratio of an 8-bit PCM system with a full-scale sinusoidal input is approximately",
     "options": [
      "25.8 dB",
      "48 dB",
      "49.9 dB",
      "97.8 dB"
     ],
     "answer": 2,
     "explanation": "For a sinusoidal input, SQNR = (6.02n + 1.76) dB, where n is the number of bits per sample.<br>SQNR = 6.02 × 8 + 1.76 = 48.16 + 1.76 = 49.9 dB.<br>Each additional bit improves the SQNR by about 6 dB (a factor of 4)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A voice signal is sampled at 8 kHz and each sample is encoded into 8 bits. The bit rate of the PCM signal is",
     "options": [
      "64 kbps",
      "8 kbps",
      "16 kbps",
      "128 kbps"
     ],
     "answer": 0,
     "explanation": "Bit rate = sampling rate × number of bits per sample.<br>Bit rate = 8000 × 8 = 64000 bits/s = 64 kbps.<br>This is the standard rate of one digital telephone channel."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 3-bit uniform quantizer has an input range of 0 to 8 V. The step size and the maximum quantization error are respectively",
     "options": [
      "1 V and ±1 V",
      "1 V and ±0.5 V",
      "2.67 V and ±1.33 V",
      "0.5 V and ±0.25 V"
     ],
     "answer": 1,
     "explanation": "Number of levels L = 2<sup>n</sup> = 2<sup>3</sup> = 8.<br>Step size Δ = range/L = 8/8 = 1 V.<br>Maximum quantization error = ±Δ/2 = ±0.5 V.<br>(The mean-square quantization noise is Δ<sup>2</sup>/12.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a PCM receiver, the original analog signal is recovered from the decoded samples by passing them through",
     "options": [
      "A high-pass filter",
      "A differentiator",
      "A quantizer",
      "A low-pass (reconstruction) filter"
     ],
     "answer": 3,
     "explanation": "The receiver first regenerates the pulses, removing noise, and the decoder converts each code word back into a quantized sample.<br>The staircase signal so obtained is passed through a low-pass reconstruction filter, with a cut-off equal to the message bandwidth, which smooths it into the analog signal."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The two types of distortion that occur in delta modulation are",
     "options": [
      "Aliasing and crosstalk",
      "Thermal noise and shot noise",
      "Slope overload distortion and granular noise",
      "Intermodulation and phase distortion"
     ],
     "answer": 2,
     "explanation": "Delta modulation transmits one bit per sample, indicating whether the signal is above or below a staircase approximation of fixed step size Δ.<br>Slope overload: when the signal changes faster than the staircase can follow (step size too small).<br>Granular noise: when the signal is nearly constant, the staircase hunts about it by ±Δ (step size too large)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A sinusoidal signal of amplitude 1 V and frequency 1 kHz is applied to a delta modulator having a step size of 0.1 V. The minimum sampling frequency required to avoid slope overload is approximately",
     "options": [
      "62.8 kHz",
      "20 kHz",
      "6.28 kHz",
      "10 kHz"
     ],
     "answer": 0,
     "explanation": "Slope overload is avoided if the maximum slope of the staircase is at least the maximum slope of the signal: Δ f<sub>s</sub> ≥ 2π f<sub>m</sub> A<sub>m</sub>.<br>f<sub>s</sub> ≥ 2π f<sub>m</sub> A<sub>m</sub>/Δ = (2π × 1000 × 1)/0.1 = 62832 Hz ≈ 62.8 kHz."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In adaptive delta modulation,",
     "options": [
      "The sampling rate is varied with the signal amplitude",
      "The step size is varied according to the slope of the input signal",
      "Eight bits are transmitted per sample",
      "No feedback is used at the transmitter"
     ],
     "answer": 1,
     "explanation": "The step size is increased when the signal is changing rapidly (a run of bits of the same polarity), which avoids slope overload.<br>It is reduced when the signal is changing slowly (alternating bits), which reduces granular noise.<br>ADM therefore gives a better signal-to-noise ratio and a wider dynamic range than linear delta modulation at the same bit rate."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In frequency division multiplexing,",
     "options": [
      "The signals share the same frequency band at different times",
      "Only digital signals can be transmitted",
      "No guard bands are required",
      "Each signal is allotted a different frequency band and all the signals are transmitted simultaneously"
     ],
     "answer": 3,
     "explanation": "In FDM each message modulates a separate sub-carrier, so the signals occupy adjacent, non-overlapping frequency bands of the channel and are sent at the same time. Guard bands between the channels prevent crosstalk. At the receiver band-pass filters separate the channels.<br>Examples: radio and television broadcasting, cable TV."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a TDM-PCM system, 24 voice channels are each sampled at 8 kHz and encoded into 8 bits, and one framing bit is added to every frame. The bit rate of the multiplexed signal is",
     "options": [
      "1.536 Mbps",
      "2.048 Mbps",
      "1.544 Mbps",
      "64 kbps"
     ],
     "answer": 2,
     "explanation": "Bits per frame = 24 × 8 + 1 = 193.<br>Frames per second = sampling rate = 8000.<br>Bit rate = 193 × 8000 = 1544000 bits/s = 1.544 Mbps.<br>This is the T1 carrier system. In time division multiplexing each channel uses the whole bandwidth in its own time slot."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Twelve voice channels, each band-limited to 4 kHz, are frequency division multiplexed without guard bands. The minimum bandwidth required is",
     "options": [
      "48 kHz",
      "4 kHz",
      "96 kHz",
      "16 kHz"
     ],
     "answer": 0,
     "explanation": "With single-sideband sub-carriers each channel occupies 4 kHz.<br>Minimum bandwidth = 12 × 4 = 48 kHz.<br>(This is the basic FDM group of telephony, 60 to 108 kHz.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The network topology shown in the figure is the",
     "options": [
      "Ring topology",
      "Star topology",
      "Bus topology",
      "Mesh topology"
     ],
     "answer": 1,
     "explanation": "In a star topology each node has a dedicated point-to-point link to a central hub or switch, and all communication passes through it.<br>A fault in one link affects only that node, and nodes are easy to add; but the whole network fails if the hub fails.<br>Bus: all nodes on one backbone cable. Ring: each node connected to two neighbours in a closed loop. Mesh: every node connected to every other node.",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of point-to-point links required to connect 6 nodes in a full mesh topology is",
     "options": [
      "6",
      "12",
      "30",
      "15"
     ],
     "answer": 3,
     "explanation": "In a full mesh every node is connected to every other node.<br>Number of links = n(n − 1)/2 = 6 × 5/2 = 15.<br>(Each node needs n − 1 = 5 ports.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of layers in the OSI reference model and in the TCP/IP model are respectively",
     "options": [
      "5 and 7",
      "7 and 7",
      "7 and 4",
      "4 and 7"
     ],
     "answer": 2,
     "explanation": "OSI model: 7 layers: physical, data link, network, transport, session, presentation and application.<br>TCP/IP model: 4 layers: network access (link), internet, transport and application."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the OSI model, routing of packets from the source to the destination across networks is the function of the",
     "options": [
      "Network layer",
      "Data link layer",
      "Transport layer",
      "Session layer"
     ],
     "answer": 0,
     "explanation": "Network layer (layer 3): logical addressing and routing of packets; routers work at this layer.<br>Data link layer (layer 2): framing, physical addressing, error and flow control between adjacent nodes.<br>Transport layer (layer 4): end-to-end delivery, segmentation and reliability. Session layer (layer 5): establishing and managing sessions."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The Internet of Things (IoT) refers to",
     "options": [
      "A network of high-speed supercomputers",
      "A network of physical objects embedded with sensors, software and connectivity that collect and exchange data over the Internet",
      "A wired telephone network",
      "A type of microprocessor architecture"
     ],
     "answer": 1,
     "explanation": "In IoT, everyday devices such as meters, appliances, vehicles and machines are given sensors, processing ability and network connectivity.<br>They collect data, exchange it over the Internet and can be monitored and controlled remotely.<br>A typical IoT architecture has a perception (sensing) layer, a network layer and an application layer. Smart meters and smart grids are examples."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The lightweight publish/subscribe messaging protocol widely used for communication between IoT devices is",
     "options": [
      "FTP",
      "SMTP",
      "HTTP",
      "MQTT"
     ],
     "answer": 3,
     "explanation": "MQTT (Message Queuing Telemetry Transport) uses a broker: devices publish messages on topics and other devices subscribe to those topics.<br>It has a very small header and low power and bandwidth requirements, so it suits constrained devices and unreliable networks.<br>CoAP is another IoT protocol. FTP, SMTP and HTTP are general Internet protocols for file transfer, e-mail and the web."
    }
   ]
  }
 ]
};
