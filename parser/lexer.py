"""
=========================================================
lexer.py

Verilog Lexical Analyzer

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

from pyverilog.vparser.lexer import VerilogLexer


class Lexer:
    """
    Wrapper around the PyVerilog lexer.
    Converts Verilog source code into tokens.
    """

    def __init__(self):

        self.lexer = VerilogLexer()

        self.lexer.build()

    # -----------------------------------------------------

    def tokenize(self, code):

        """
        Tokenize Verilog source code.

        Parameters
        ----------
        code : str
            Verilog source code.

        Returns
        -------
        list
            List of tokens.
        """

        self.lexer.input(code)

        tokens = []

        while True:

            token = self.lexer.token()

            if token is None:
                break

            tokens.append(token)

        return tokens

    # -----------------------------------------------------

    def print_tokens(self, code):

        """
        Print all tokens.
        """

        tokens = self.tokenize(code)

        print("\n========== VERILOG TOKENS ==========\n")

        for token in tokens:

            print(
                f"{token.type:20}"
                f"{str(token.value):25}"
                f"Line : {token.lineno}"
            )

    # -----------------------------------------------------

    def token_count(self, code):

        """
        Returns total number of tokens.
        """

        return len(self.tokenize(code))


# =========================================================
# Test
# =========================================================

if __name__ == "__main__":

    sample_code = """

module and_gate(

input a,

input b,

output y

);

assign y = a & b;

endmodule

"""

    lexer = Lexer()

    lexer.print_tokens(sample_code)

    print("\nTotal Tokens :", lexer.token_count(sample_code))
