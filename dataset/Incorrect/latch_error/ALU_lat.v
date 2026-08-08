module alu(
    input [3:0] A,
    input [3:0] B,
    input [2:0] Sel,
    output reg [3:0] Y
);

always @(*) begin

    case(Sel)

        3'b000: Y = A + B;
        3'b001: Y = A - B;
        3'b010: Y = A & B;
        3'b011: Y = A | B;

        // Missing remaining cases

    endcase

end

endmodule
