import os
from pyverilog.vparser.parser import parse
from pyverilog.vparser.parser import ParseError


class ASTBuilder:

    def __init__(self):
        self.ast = None
        self.directives = None
        self.error = None

    def build(self, verilog_file):

        if not os.path.isfile(verilog_file):
            self.error = f"File not found: {verilog_file}"
            print(f"[ERROR] {self.error}")
            return None

        try:
            self.ast, self.directives = parse(
                [verilog_file],
                debug=False
            )

            print(f"[SUCCESS] Parsed: {verilog_file}")

            return self.ast

        except ParseError as e:
            self.ast = None
            self.directives = None
            self.error = str(e)

            print(f"[SYNTAX ERROR] {verilog_file}")
            print(f"              {e}")

            return None

        except Exception as e:
            self.ast = None
            self.directives = None
            self.error = str(e)

            print(f"[ERROR] {verilog_file}")
            print(f"       {e}")

            return None

    def get_ast(self):
        return self.ast

    def get_directives(self):
        return self.directives

    def get_error(self):
        return self.error
