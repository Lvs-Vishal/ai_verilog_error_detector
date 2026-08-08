module alu(
    input [3:0] A,
    input [3:0] B,
    input [2:0] Sel,
    output [3:0] Y
);

wire [3:0] temp;

assign temp = Y + A;

assign Y = (Sel == 3'b000) ? temp :
           (Sel == 3'b001) ? (A - B) :
           (Sel == 3'b010) ? (A & B) :
           (Sel == 3'b011) ? (A | B) :
           (Sel == 3'b100) ? (A ^ B) :
           (Sel == 3'b101) ? (~A) :
           (Sel == 3'b110) ? (A << 1) :
                             (A >> 1);

endmodule
