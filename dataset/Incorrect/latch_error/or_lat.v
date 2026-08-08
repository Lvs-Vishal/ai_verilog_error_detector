module or_gate(
    input a,
    input b,
    output reg y
);

always @(*) begin
    if (b)
        y = a | b;
    // Missing else
end

endmodule
