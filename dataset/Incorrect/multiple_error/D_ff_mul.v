module dff(

input clk,
input d,
output reg q

);

always @(posedge clk)
begin
    q <= ~data_in;
end

endmodule
