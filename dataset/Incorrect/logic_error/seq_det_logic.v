module sequence_detector(
    input clk,
    input x,
    output reg y
);

reg [1:0] state;

parameter S0 = 2'b00;
parameter S1 = 2'b01;
parameter S2 = 2'b10;

always @(posedge clk)
begin

    y <= 0;

    case(state)

        S0:
            if(x)
                state <= S1;

        S1:
            if(x)
                state <= S1;
            else
                state <= S2;

        S2:
        begin
            if(!x)          // Should be if(x)
            begin
                y <= 1;
                state <= S0;
            end
            else
                state <= S1;
        end

        default:
            state <= S0;

    endcase

end

endmodule
