module comparator (
    input  [3:0] A,
    input  [3:0] B,
    output       equal,
    output       greater,
    output       less
);

assign equal   = (A == B);
assign greater = (A > B);
assign less    = (A < B);

endmodule
