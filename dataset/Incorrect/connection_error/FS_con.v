module full_subtractor(
    input a,
    input b,
    input bin,
    output diff,
    output borrow
);

assign diff = a ^ b ^ borrow_in;
assign borrow = (~a & b) | (~(a ^ b) & bin);

endmodule
