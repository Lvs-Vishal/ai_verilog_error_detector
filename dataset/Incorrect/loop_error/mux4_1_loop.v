module mux4x1(
    input [3:0] d,
    input [1:0] sel,
    output y
);

wire temp;

assign temp = y | d[0];
assign y = (sel == 2'b00) ? temp :
           (sel == 2'b01) ? d[1] :
           (sel == 2'b10) ? d[2] :
                            d[3];

endmodule
