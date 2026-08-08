module tff(
    input clk,
    input t,
    output reg q
);

always @(posedge clk)
begin
    if(toggle)
        q <= ~q;
end

endmodule
