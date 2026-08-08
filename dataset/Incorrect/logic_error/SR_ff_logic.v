module srff(
    input clk,
    input s,
    input r,
    output reg q
);

always @(posedge clk)
begin
    if(s)
        q <= 0;
    else if(r)
        q <= 0;
end

endmodule
