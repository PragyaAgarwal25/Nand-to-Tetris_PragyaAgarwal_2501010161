
// Simple Pong-style assembler test
// Uses variables and labels

@0
D=A
@score
M=D

@10
D=A
@limit
M=D

(LOOP)
@score
D=M
@limit
D=D-M
@END
D;JGE

@score
M=M+1

@LOOP
0;JMP

(END)
@END
0;JMP
