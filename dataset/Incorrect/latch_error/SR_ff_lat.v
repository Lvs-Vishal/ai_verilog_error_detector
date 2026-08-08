module srff_latch(

input clk,
input s,
input r,
output reg q

);

reg next_q;

always @(*) begin

    if(s)
        next_q = 1;

    else if(r)
        next_q = 0;

    // Missing S=0,R=0 case

end

always @(posedge clk)
begin
    q <= next_q;
end

endmodule
