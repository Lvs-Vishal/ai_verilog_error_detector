module mux2x1(
    input a,
    input b,
    input sel,
    output y
);

wire temp;

assign temp = y & sel;
assign y = sel ? temp : a;

endmodule
