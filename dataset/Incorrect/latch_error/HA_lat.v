module half_adder(
    input a,
    input b,
    output reg sum,
    output reg carry
);

always @(*) begin
    if(a) begin
        sum = a ^ b;
        carry = a & b;
    end
    // Missing else
end

endmodule
