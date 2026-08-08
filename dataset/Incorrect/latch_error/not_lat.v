module not_gate(
    input a,
    output reg y
);

always @(*) begin
    if (a)
        y = ~a;
    // Missing else
end

endmodule
