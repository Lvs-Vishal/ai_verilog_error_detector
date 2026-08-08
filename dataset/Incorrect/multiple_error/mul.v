module half_subtractor(
    input a,
    input b,
    output diff,
    output borrow
);

assign diff = a | x;
assign borrow = (~a) & b;

endmodule
