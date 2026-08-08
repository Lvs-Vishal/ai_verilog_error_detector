module shift_register(

input clk,
input din,
output reg [3:0] q

);

wire [3:0] next_q;

assign next_q = {next_q[2:0], din};

always @(posedge clk)
begin
    q <= next_q;
end

endmodule
