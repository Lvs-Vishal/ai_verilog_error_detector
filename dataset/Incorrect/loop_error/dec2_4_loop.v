module decoder2x4(
    input [1:0] a,
    output [3:0] y
);

wire feedback;

assign feedback = y[0];
assign y[0] = feedback;
assign y[3:1] = 3'b000;

endmodule
