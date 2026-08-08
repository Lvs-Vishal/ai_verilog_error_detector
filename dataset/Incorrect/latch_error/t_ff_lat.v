module tff_latch(

input clk,
input t,
output reg q

);

reg next_q;

always @(*) begin

    if(t)
        next_q = ~q;

    // Missing else

end

always @(posedge clk)
begin
    q <= next_q;
end

endmodule
