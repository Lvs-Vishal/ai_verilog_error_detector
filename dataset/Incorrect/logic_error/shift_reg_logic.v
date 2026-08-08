module shift_register(
    input clk,
    input din,
    output reg [3:0] q
);

always @(posedge clk)
begin
    q <= {din, q[3:1]};
end

endmodule
