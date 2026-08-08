module johnson_counter(
    input clk,
    output reg [3:0] q
);

always @(posedge clk)
begin
    q <= {q[2:0], ~johnson[3]};
end

endmodule
