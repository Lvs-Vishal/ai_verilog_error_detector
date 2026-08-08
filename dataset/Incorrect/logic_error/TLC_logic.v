module traffic_light_controller(
    input clk,
    output reg [1:0] light
);

parameter RED = 2'b00;
parameter GREEN = 2'b01;
parameter YELLOW = 2'b10;

always @(posedge clk)
begin
    case(light)
        RED: light <= GREEN;
        GREEN: light <= YELLOW;
        YELLOW: light <= GREEN; // Should go to RED
        default: light <= RED;
    endcase
end

endmodule
