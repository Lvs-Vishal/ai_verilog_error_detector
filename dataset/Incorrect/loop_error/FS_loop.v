module full_subtractor(
    input a,
    input b,
    input bin,
    output diff,
    output borrow
);

wire temp;

assign temp = diff ^ a;
assign diff = temp ^ b ^ bin;
assign borrow = (~a & b) | (~(a ^ b) & bin);

endmodule
