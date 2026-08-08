module counter(

input clk,
output reg [3:0] count

);

wire [3:0] next_count;

assign next_count = next_count + 1;

always @(posedge clk)
begin
    count <= next_count;
end

endmodule
