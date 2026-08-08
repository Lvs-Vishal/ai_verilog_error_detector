module decoder2x4(
    input [1:0] a,
    output [3:0] y
);

assign y = 4'b0001 << (addr + 1);

endmodule
