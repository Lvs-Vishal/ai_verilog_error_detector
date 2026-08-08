module srff(
    input clk,
    input s,
    input r,
    output reg q
);

always @(posedge clk)
begin
    if(s)
        q <= 1;
    else if(reset_in)
        q <= 0;
end

endmodule
