module johnson_counter(

input clk,
output reg [3:0] q

);

wire [3:0] next_q;

assign next_q = {next_q[2:0], ~next_q[3]};

always @(posedge clk)
begin
    q <= next_q;
end

endmodule
