module encoder4x2(
    input [3:0] d,
    output reg [1:0] y
);

always @(*) begin
    if(d == 4'b0001)
        y = 2'b00;
    else if(d == 4'b0010)
        y = 2'b01;
    // Missing other inputs
end

endmodule
