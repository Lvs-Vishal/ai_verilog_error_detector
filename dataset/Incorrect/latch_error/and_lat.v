module and_gate(
    input a,
    input b,
    output reg y
);

always @(*) begin
    if (a)
        y = a & b;
    // Missing else
end

endmodule
