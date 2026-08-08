module vending_machine(

input coin,
output reg dispense

);

always @(*) begin

    dispense = dispense;

    if(coin)
        dispense = 1;

end

endmodule
