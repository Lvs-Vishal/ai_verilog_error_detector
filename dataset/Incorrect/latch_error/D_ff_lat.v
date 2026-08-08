module dff_latch(

input clk,
input enable,
input d,
output reg q

);

reg next_q;

always @(*) begin

    if(enable)
        next_q = d;

    // Missing else
    // next_q retains previous value (Latch)

end

always @(posedge clk)
begin
    q <= next_q;
end

endmodule
