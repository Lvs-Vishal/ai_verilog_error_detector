module ring_counter(
    input clk,
    output reg [3:0] q
);

always @(posedge clk)
begin
    q <= {ring[2:0], ring[3]};
end

endmodule
