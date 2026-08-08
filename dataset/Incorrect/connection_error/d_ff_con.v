module dff(
    input clk,
    input d,
    output reg q
);

always @(posedge clk)
begin
    q <= d_in;
end

endmodule
