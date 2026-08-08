module srff(

input clk,
input s,
input r,
output reg q

);

wire next_q;

assign next_q = (s) ? 1'b1 :
                (r) ? 1'b0 :
                 next_q;

always @(posedge clk)
begin
    q <= next_q;
end

endmodule
