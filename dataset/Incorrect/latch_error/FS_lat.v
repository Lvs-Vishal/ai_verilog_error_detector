module full_subtractor(
    input a,
    input b,
    input bin,
    output reg diff,
    output reg borrow
);

always @(*) begin
    if(bin) begin
        diff = a ^ b ^ bin;
        borrow = (~a & b) | (~(a ^ b) & bin);
    end
    // Missing else
end

endmodule
