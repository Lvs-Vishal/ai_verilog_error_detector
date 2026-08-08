module shift_register(
    input clk,
    input din,
    output reg [3:0] q
);

always @(posedge clk)
begin
    q <= {q[2:0], serial_data};
end

endmodule
