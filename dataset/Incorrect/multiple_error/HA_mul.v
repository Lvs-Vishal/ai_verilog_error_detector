module half_adder(
    input a,
    input b,
    output sum,
    output carry
);

assign sum = a | c;
assign carry = a & b;

endmodule
