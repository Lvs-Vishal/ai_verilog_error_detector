module SR_ff (
    input clk,
    input rst,
    input S,
    input R,
    output reg Q
);

always @(posedge clk or posedge rst) begin
    if (rst) begin
        Q <= 1'b0;
    end
    else begin
        case ({S, R})
            2'b00: Q <= Q;
            2'b01: Q <= 1'b0;
            2'b10: Q <= 1'b1;
            2'b11: Q <= 1'bx;
            default: Q <= 1'b0;
        endcase
    end
end

endmodule
