module shift_register_latch(

input clk,
input enable,
input din,
output reg [3:0] q

);

reg [3:0] next_q;

always @(*) begin

    if(enable)
        next_q = {q[2:0],din};

    // Missing else

end

always @(posedge clk)
begin
    q <= next_q;
end

endmodule
