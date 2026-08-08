module seq_det (
    input clk,
    input rst,
    input din,
    output reg dout
);

parameter S0 = 2'b00;
parameter S1 = 2'b01;
parameter S2 = 2'b10;
parameter S3 = 2'b11;

reg [1:0] state;
reg [1:0] next_state;

always @(posedge clk or posedge rst) begin
    if (rst) begin
        state <= S0;
    end
    else begin
        state <= next_state;
    end
end

always @(*) begin
    next_state = S0;
    dout = 1'b0;

    case (state)
        S0: begin
            if (din)
                next_state = S1;
            else
                next_state = S0;
        end

        S1: begin
            if (din)
                next_state = S1;
            else
                next_state = S2;
        end

        S2: begin
            if (din)
                next_state = S3;
            else
                next_state = S0;
        end

        S3: begin
            if (din) begin
                next_state = S1;
                dout = 1'b1;
            end
            else begin
                next_state = S2;
            end
        end

        default: begin
            next_state = S0;
            dout = 1'b0;
        end
    endcase
end

endmodule
