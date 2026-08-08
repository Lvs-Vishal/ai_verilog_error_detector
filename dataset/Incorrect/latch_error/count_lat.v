module counter_latch(

input clk,
input enable,
output reg [3:0] count

);

reg [3:0] next_count;

always @(*) begin

    if(enable)
        next_count = count + 1;

    // Missing else

end

always @(posedge clk)
begin
    count <= next_count;
end

endmodule
