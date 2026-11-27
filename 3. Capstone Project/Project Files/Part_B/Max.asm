
// Compares RAM[0] and RAM[1]
// Stores the greater value in RAM[2]

@R0
D=M
@R1
D=D-M
@FIRST
D;JGT

@R1
D=M
@OUTPUT
0;JMP

(FIRST)
@R0
D=M

(OUTPUT)
@R2
M=D

(END)
@END
0;JMP
