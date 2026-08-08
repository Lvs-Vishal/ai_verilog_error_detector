module half_adder(
    input a,
    input b,
    output sum,
    output carry
);

wire temp;

assign temp = sum ^ a;
assign sum = temp ^ b;
assign carry = a & b;

endmodule
