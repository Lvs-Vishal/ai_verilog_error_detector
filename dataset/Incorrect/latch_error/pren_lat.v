module priority_encoder4x2(
    input [3:0] d,
    output reg [1:0] y
);

always @(*) begin
    casex(d)
        4'b1xxx: y = 2'b11;
        4'b01xx: y = 2'b10;
        4'b001x: y = 2'b01;
        // Missing 4'b0001 and default
    endcase
end

endmodule
