module jkff(

input clk,
input j,
input k,
output reg q

);

wire next_q;

assign next_q = next_q & j;

always @(posedge clk)
begin
    q <= next_q;
end

endmodule
