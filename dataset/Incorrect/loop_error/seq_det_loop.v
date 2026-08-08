module sequence_detector(

input x,
output reg y

);

always @(*) begin

    y = y;

    if(x)
        y = 1;

end

endmodule
