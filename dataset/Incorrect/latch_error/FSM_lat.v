module vending_machine(

input [1:0] state,
output reg dispense

);

parameter S0=2'b00;
parameter S1=2'b01;
parameter S2=2'b10;

always @(*) begin

    if(state==S2)
        dispense=1;

    // Missing else

end

endmodule
