module comparator2bit(
    input [1:0] a,
    input [1:0] b,
    output reg equal,
    output reg greater,
    output reg less
);

always @(*) begin
    if(a == b) begin
        equal = 1;
        greater = 0;
        less = 0;
    end
    else if(a > b) begin
        equal = 0;
        greater = 1;
        less = 0;
    end
    // Missing else for a < b
end

endmodule
