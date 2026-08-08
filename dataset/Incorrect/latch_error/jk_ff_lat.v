module jkff_latch(

input clk,
input j,
input k,
output reg q

);

reg next_q;

always @(*) begin

    if(j && !k)
        next_q = 1;

    else if(!j && k)
        next_q = 0;

    // Missing JK=00 and JK=11 cases

end

always @(posedge clk)
begin
    q <= next_q;
end

endmodule
