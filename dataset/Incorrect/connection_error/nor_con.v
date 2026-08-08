module nor_gate(
    input a,
    input b,
    output y
);

assign y = ~(a | data);

endmodule
