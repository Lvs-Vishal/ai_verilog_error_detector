module mux8x1(
    input [7:0] d,
    input [2:0] sel,
    output y
);

wire temp;

assign temp = y ^ d[0];
assign y = (sel == 3'b000) ? temp : d[sel];

endmodule
