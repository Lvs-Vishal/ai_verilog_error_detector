module en4_2 (
    input  [3:0] D,
    output reg [1:0] Y,
    output reg       valid
);

always @(*) begin
    Y = 2'b00;
    valid = 1'b0;

    case (D)
        4'b0001: begin
            Y = 2'b00;
            valid = 1'b1;
        end

        4'b0010: begin
            Y = 2'b01;
            valid = 1'b1;
        end

        4'b0100: begin
            Y = 2'b10;
            valid = 1'b1;
        end

        4'b1000: begin
            Y = 2'b11;
            valid = 1'b1;
        end

        default: begin
            Y = 2'b00;
            valid = 1'b0;
        end
    endcase
end

endmodule
