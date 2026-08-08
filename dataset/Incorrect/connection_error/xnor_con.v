module xnor_gate(
    input a,
    input b,
    output y
);

assign y = ~(sig ^ b);

endmodule
