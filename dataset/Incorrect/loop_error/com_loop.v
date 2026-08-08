module comparator2bit(
    input [1:0] a,
    input [1:0] b,
    output equal,
    output greater,
    output less
);

wire temp;

assign temp = equal;
assign equal = temp;
assign greater = (a > b);
assign less = (a < b);

endmodule
