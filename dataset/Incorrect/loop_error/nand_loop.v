module nand_gate(
    input a,
    input b,
    output y
);

wire temp;

assign temp = ~(y & a);
assign y = ~(temp & b);

endmodule
