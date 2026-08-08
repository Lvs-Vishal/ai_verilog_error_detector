module vending_machine(
    input clk,
    input coin,
    output reg dispense
);

reg [1:0] state;

parameter S0 = 2'b00;
parameter S1 = 2'b01;
parameter S2 = 2'b10;

always @(posedge clk)
begin
    dispense <= 0;

    case(state)

        S0:
        begin
            if(coin)
            begin
                dispense <= 1;      // Wrong
                state <= S0;         // Should move to S1
            end
        end

        S1:
        begin
            if(coin)
                state <= S2;
        end

        S2:
        begin
            dispense <= 1;
            state <= S0;
        end

        default:
            state <= S0;

    endcase
end

endmodule
