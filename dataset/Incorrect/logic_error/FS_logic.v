module full_subtractor(
    input a,
    input b,
    input bin,
    output diff,
    output borrow
);

assign diff = a ^ b;
assign borrow = (~a & b) | (~(a ^ b) & bin);

endmodule
