module full_adder(
    input a,
    input b,
    input cin,
    output sum,
    output cout
);

wire temp;

assign temp = sum ^ a;
assign sum = temp ^ b ^ cin;
assign cout = (a & b) | (b & cin) | (a & cin);

endmodule
