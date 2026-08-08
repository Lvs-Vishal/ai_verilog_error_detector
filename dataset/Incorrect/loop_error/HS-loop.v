module half_subtractor(
    input a,
    input b,
    output diff,
    output borrow
);

wire temp;

assign temp = diff ^ a;
assign diff = temp ^ b;
assign borrow = (~a) & b;

endmodule
