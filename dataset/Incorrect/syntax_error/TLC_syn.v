module TLC (
    input  clk,
    input  rst,
    output reg red,
    output reg yellow,
    output reg green
);

reg [1:0] state;

parameter RED    = 2'b00;
parameter GREEN  = 2'b01;
parameter YELLOW = 2'b10;

always @(posedge clk or posedge rst) begin
    if (rst) begin
        state <= RED;
    end
    else begin
        case (state)
            RED: begin
                state <= GREEN;
            end

            GREEN: begin
                state <= YELLOW;
            end

            YELLOW: begin
                state <= RED;
            end

            default: begin
                state <= RED;
            end
        endcase
    end
end

always @(*) begin
    red    = 1'b0;
    yellow = 1'b0;
    green  = 1'b0;

    case (state)
        RED:    red    = 1'b1;
        GREEN:  green  = 1'b1;
        YELLOW: yellow = 1'b1;

        default: begin
            red    = 1'b1;
            yellow = 1'b0;
            green  = 1'b0;
        end
    endcase
end

endmodule
