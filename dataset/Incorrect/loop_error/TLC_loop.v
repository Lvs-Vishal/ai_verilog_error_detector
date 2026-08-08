module traffic_light_controller(

input [1:0] state,
output reg [1:0] light

);

parameter RED    = 2'b00;
parameter GREEN  = 2'b01;
parameter YELLOW = 2'b10;

always @(*) begin

    light = light;

    if(state == RED)
        light = GREEN;

end

endmodule
