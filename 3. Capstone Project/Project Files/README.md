NAND to Tetris Capstone Project --- K = 61
Course: NAND to Tetris -- I (ETCCNT301)
University: K.R. Mangalam University
Project: Design, Implementation, and Verification of the Hack
Computer System
Project Overview
This capstone project implements and verifies the Hack computer system
through three parts:
1. Part A -- Hardware Architecture: HDL implementation of the CPU,
   Memory, and top-level Computer.
2. Part B -- Hack Assembler: A Python two-pass assembler that
   converts Hack assembly (.asm) programs into 16-bit machine-code
   (.hack) instructions.
3. Part C -- Interactive Box Program: A Hack assembly program that
   displays a black rectangle on the screen while a keyboard key is
   pressed and clears it when the key is released.
Personal Configuration (K = 61)
The project-specific requirements are calculated using the last two
digits of the student's roll number.
  Parameter                         Calculation            Required value
  Personal number                           ---                    61

  Assembler feature                61 % 3 = 1             Print a clear
invalid-instruction error
with its source line
number

  Starting screen row                       ---                    61

  Box height                                ---               20 rows

  Box width               16 × ((61 % 4) + 1)             32 pixels
Screen words per                    32 / 16               2 words
row
The rectangle covers rows 61 through 80. It begins at the left edge
of the screen.
Project Structure
The following is the suggested organization of the project files. Keep
the folder names consistent with the files in your repository.
NAND-TO-TETRIS-CAPSTONE/
│
├── PARTA/
│   ├── CPU.hdl
│   ├── Memory.hdl
│   └── Computer.hdl
│
├── PARTB/
│   ├── assembler.py
│   ├── Add.asm
│   ├── Max.asm
│   ├── Rect.asm
│   └── Pong.asm
│
├── PARTC/
│   ├── Box.asm
│   └── Box.hack
│
├── SCREENSHOT/
│   ├── CPU test screenshot
│   ├── Memory test screenshot
│   ├── Computer test screenshots
│   ├── Assembler output screenshots
│   └── Box emulator screenshots
│
└── README.md
Part A --- Hack Computer Hardware
The HDL files connect the main components of the Hack computer:
- CPU.hdl: Handles instruction decoding, ALU operations,
  registers, and jump control.
- Memory.hdl: Provides access to RAM, the screen memory map, and
  the keyboard memory map.
- Computer.hdl: Connects the CPU, memory, and instruction ROM to
  form the complete Hack computer.
Verification
Run the supplied test scripts in the Nand to Tetris Hardware Simulator:
- CPU.tst
- Memory.tst
- ComputerAdd.tst
- ComputerMax.tst
- ComputerRect.tst
Save screenshots of the test results in the screenshot folder.
Part B --- Python Two-Pass Assembler
The assembler translates Hack assembly instructions into 16-bit binary
machine instructions.
Pass 1 --- Symbol Resolution
- Removes comments and blank lines.
- Identifies labels and records their ROM addresses.
- Initializes predefined Hack symbols.
- Tracks the instruction address.
Pass 2 --- Machine-Code Generation
- Converts A-instructions into 16-bit binary instructions.
- Converts C-instructions using the computation, destination, and jump
  fields.
- Assigns new variables to consecutive RAM addresses starting from
  address 16.
K = 61 Custom Feature
Since 61 % 3 = 1, the assembler must handle invalid instructions
gracefully.

When an invalid instruction is encountered, it should display a clear
message containing the source line number, for example:
Line 7: invalid instruction
The assembler should report the error instead of terminating with an
unhandled crash.
Assembler Testing
Test the assembler using:
- Add.asm
- Max.asm
- Rect.asm
- Pong.asm
- An invalid-instruction test input to verify the K = 61 feature.
Compare valid program outputs with the official Hack assembler output.
Part C --- Interactive Box Program
Box.asm draws a black rectangle on the Hack screen while any keyboard
key is pressed.
Required behavior
- When a key is pressed (KBD != 0), the rectangle is drawn in black.
- When the key is released (KBD == 0), the rectangle area is
  cleared.
- The rectangle starts at row 61.
- The rectangle is 20 rows high and 32 pixels wide.
Screen Address Calculation
Each screen row contains 32 words, and each word represents 16
horizontal pixels.
Starting address = SCREEN + (32 × row)
SCREEN = 16384
Starting row = 61

Starting address = 16384 + (32 × 61)
                 = 18336
Two consecutive screen words are updated per row to create the required
32-pixel width.
Running the Program
1. Open the Hack CPU Emulator.
2. Load the Box.hack file into the ROM.
3. Run the program.
4. Press a key and verify that the black rectangle appears.
5. Release the key and verify that the rectangle disappears.
Tools and Technologies
- Nand to Tetris Hardware Simulator
- Nand to Tetris CPU Emulator
- HDL (Hardware Description Language)
- Python
- Hack Assembly Language
- Git and GitHub
Screenshots
Add screenshots as evidence of your implementation and testing:
1. CPU HDL test result.
2. Memory HDL test result.
3. ComputerAdd, ComputerMax, and ComputerRect test results.
4. Assembler compilation outputs.
5. Invalid-instruction test showing the line-numbered error for K = 61.
6. CPU Emulator showing the rectangle while a key is pressed.
7. CPU Emulator showing the cleared screen after the key is released.
Conclusion
This project demonstrates the construction and verification of the Hack
computer, the development of a two-pass assembler in Python, and the use
of memory-mapped screen and keyboard operations. The personalized K = 61
requirements specify line-numbered invalid-instruction reporting and an
interactive rectangle beginning at screen row 61, with a height of 20
rows and a width of 32 pixels.