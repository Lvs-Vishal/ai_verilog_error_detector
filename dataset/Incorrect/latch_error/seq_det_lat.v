module sequence_detector(

input [1:0] state,
input x,
output reg y

);

parameter S0=2'b00;
parameter S1=2'b01;
parameter S2=2'b10;

always @(*) begin

    if(state==S2 && x)
        y=1;

    // Missing else

end

endmodule
