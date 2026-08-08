module mux2x1(
    input a,
    input b,
    input sel,
    output reg y
);

always @(*) begin
    if(sel)
        y = b;
    // Missing else
end

endmodule
