module half_subtractor(
    input a,
    input b,
    output reg diff,
    output reg borrow
);

always @(*) begin
    if(a) begin
        diff = a ^ b;
        borrow = (~a) & b;
    end
    // Missing else
end

endmodule
