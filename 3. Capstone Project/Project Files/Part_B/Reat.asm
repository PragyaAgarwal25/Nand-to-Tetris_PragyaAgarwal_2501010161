
// Draws a rectangle on the screen
// Height is stored in RAM[0]

@R0
D=M
@counter
M=D

@SCREEN
D=A
@address
M=D

(LOOP)
@counter
D=M
@END
D;JLE

@address
A=M
M=-1

@address
D=M
@32
D=D+A
@address
M=D

@counter
MD=M-1

@LOOP
0;JMP

(END)
@END
0;JMP
