module counter(
    input clk,
    output reg [3:0] count
);

always @(posedge clk)
begin
    count <= count_reg + 1;
end

endmodule
