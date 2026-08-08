module tff(

input clk,
input t,
output reg q

);

wire feedback;

assign feedback = feedback ^ t;

always @(posedge clk)
begin
    q <= feedback;
end

endmodule
