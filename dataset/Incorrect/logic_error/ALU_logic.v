module alu(
    input [3:0] A,
    input [3:0] B,
    input [2:0] Sel,
    output reg [3:0] Y
);

always @(*) begin
    case(Sel)
        3'b000: Y = A - B;      // Should be A + B
        3'b001: Y = A - B;
        3'b010: Y = A | B;      // Should be A & B
        3'b011: Y = A | B;
        3'b100: Y = A ^ B;
        3'b101: Y = ~A;
        3'b110: Y = A << 1;
        3'b111: Y = A >> 1;
        default: Y = 4'b0000;
    endcase
end

endmodule
