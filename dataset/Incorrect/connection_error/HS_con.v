module half_subtractor(
    input a,
    input b,
    output diff,
    output borrow
);

assign diff = a ^ b;
assign borrow = (~x) & b;

endmodule
