"""
Compiler Construction Mini Project
Topic: Tuple Creation in Python - Syntax Analyzer

This program implements a simple recursive descent parser
that validates Python tuple syntax based on the CFG defined
in cfg/grammar.txt.
"""

import sys

# ============================================================
# ANSI COLOR CODES (for beautiful terminal output)
# ============================================================

class Color:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    # Colors
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    # Backgrounds
    BG_GREEN  = "\033[42m"
    BG_RED    = "\033[41m"
    BG_BLUE   = "\033[44m"
    BG_YELLOW = "\033[43m"


# ============================================================
# TOKENIZER (Lexical Analyzer)
# ============================================================

# Token types
TOKEN_LPAREN = 'LPAREN'
TOKEN_RPAREN = 'RPAREN'
TOKEN_COMMA = 'COMMA'
TOKEN_NUMBER = 'NUMBER'
TOKEN_STRING = 'STRING'
TOKEN_IDENTIFIER = 'IDENTIFIER'
TOKEN_EOF = 'EOF'


class Token:
    """Represents a single token with its type and value."""
    def __init__(self, type, value):
        self.type = type
        self.value = value

    def __repr__(self):
        return f'Token({self.type}, {self.value!r})'


class Lexer:
    """Breaks input string into tokens (lexical analysis)."""

    def __init__(self, text):
        self.text = text
        self.pos = 0

    def skip_whitespace(self):
        """Skip spaces, tabs, newlines."""
        while self.pos < len(self.text) and self.text[self.pos] in ' \t\n\r':
            self.pos += 1

    def read_number(self):
        """Read an integer or float number."""
        start = self.pos
        if self.text[self.pos] == '-':
            self.pos += 1
        while self.pos < len(self.text) and self.text[self.pos].isdigit():
            self.pos += 1
        if self.pos < len(self.text) and self.text[self.pos] == '.':
            self.pos += 1
            while self.pos < len(self.text) and self.text[self.pos].isdigit():
                self.pos += 1
        return self.text[start:self.pos]

    def read_string(self):
        """Read a quoted string ('...' or \"...\")."""
        quote_char = self.text[self.pos]
        self.pos += 1
        start = self.pos
        while self.pos < len(self.text) and self.text[self.pos] != quote_char:
            self.pos += 1
        if self.pos >= len(self.text):
            raise SyntaxError("Unterminated string literal")
        result = self.text[start:self.pos]
        self.pos += 1
        return f'{quote_char}{result}{quote_char}'

    def read_identifier(self):
        """Read a variable name (letters, digits, underscores)."""
        start = self.pos
        while self.pos < len(self.text) and (self.text[self.pos].isalnum() or self.text[self.pos] == '_'):
            self.pos += 1
        return self.text[start:self.pos]

    def tokenize(self):
        """Convert input string into a list of tokens."""
        tokens = []
        while self.pos < len(self.text):
            self.skip_whitespace()
            if self.pos >= len(self.text):
                break

            char = self.text[self.pos]

            if char == '(':
                tokens.append(Token(TOKEN_LPAREN, '('))
                self.pos += 1
            elif char == ')':
                tokens.append(Token(TOKEN_RPAREN, ')'))
                self.pos += 1
            elif char == ',':
                tokens.append(Token(TOKEN_COMMA, ','))
                self.pos += 1
            elif char == '"' or char == "'":
                tokens.append(Token(TOKEN_STRING, self.read_string()))
            elif char.isdigit() or (char == '-' and self.pos + 1 < len(self.text) and self.text[self.pos + 1].isdigit()):
                tokens.append(Token(TOKEN_NUMBER, self.read_number()))
            elif char.isalpha() or char == '_':
                tokens.append(Token(TOKEN_IDENTIFIER, self.read_identifier()))
            else:
                raise SyntaxError(f"Unexpected character: '{char}' at position {self.pos}")

        tokens.append(Token(TOKEN_EOF, None))
        return tokens


# ============================================================
# PARSER (Syntax Analyzer) - Recursive Descent
# ============================================================

class Parser:
    """
    Recursive descent parser for Python tuple syntax.

    Implements the CFG:
        S            -> TUPLE
        TUPLE        -> ( ELEMENTS ) | ( ) | ( ELEMENT , )
        ELEMENTS     -> ELEMENT | ELEMENTS , ELEMENT
        ELEMENT      -> NUMBER | STRING | IDENTIFIER | NESTED_TUPLE
        NESTED_TUPLE -> TUPLE
    """

    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.derivation_steps = []

    def current_token(self):
        return self.tokens[self.pos]

    def consume(self, expected_type):
        token = self.current_token()
        if token.type != expected_type:
            raise SyntaxError(
                f"Expected {expected_type} but got {token.type} ('{token.value}')"
            )
        self.pos += 1
        return token

    def parse(self):
        self.derivation_steps.append("S -> TUPLE  [Rule 1]")
        result = self.parse_tuple()
        if self.current_token().type != TOKEN_EOF:
            raise SyntaxError(
                f"Unexpected token after tuple: {self.current_token()}"
            )
        return result

    def parse_tuple(self):
        self.consume(TOKEN_LPAREN)

        if self.current_token().type == TOKEN_RPAREN:
            self.derivation_steps.append("TUPLE -> ( )  [Rule 3]")
            self.consume(TOKEN_RPAREN)
            return ()

        elements = [self.parse_element()]

        if self.current_token().type == TOKEN_COMMA:
            self.consume(TOKEN_COMMA)
            if self.current_token().type == TOKEN_RPAREN:
                self.derivation_steps.append("TUPLE -> ( ELEMENT , )  [Rule 4]")
                self.consume(TOKEN_RPAREN)
                return tuple(elements)

            self.derivation_steps.append("TUPLE -> ( ELEMENTS )  [Rule 2]")
            self.derivation_steps.append("ELEMENTS -> ELEMENTS , ELEMENT  [Rule 6]")
            elements.append(self.parse_element())
            while self.current_token().type == TOKEN_COMMA:
                self.consume(TOKEN_COMMA)
                if self.current_token().type == TOKEN_RPAREN:
                    break
                self.derivation_steps.append("ELEMENTS -> ELEMENTS , ELEMENT  [Rule 6]")
                elements.append(self.parse_element())

        self.consume(TOKEN_RPAREN)
        return tuple(elements)

    def parse_element(self):
        token = self.current_token()

        if token.type == TOKEN_NUMBER:
            self.derivation_steps.append(f"ELEMENT -> NUMBER ({token.value})  [Rule 7]")
            self.consume(TOKEN_NUMBER)
            if '.' in token.value:
                return float(token.value)
            return int(token.value)

        elif token.type == TOKEN_STRING:
            self.derivation_steps.append(f"ELEMENT -> STRING ({token.value})  [Rule 8]")
            self.consume(TOKEN_STRING)
            return token.value.strip("'\"")

        elif token.type == TOKEN_IDENTIFIER:
            self.derivation_steps.append(f"ELEMENT -> IDENTIFIER ({token.value})  [Rule 9]")
            self.consume(TOKEN_IDENTIFIER)
            return token.value

        elif token.type == TOKEN_LPAREN:
            self.derivation_steps.append("ELEMENT -> NESTED_TUPLE  [Rule 10]")
            self.derivation_steps.append("NESTED_TUPLE -> TUPLE  [Rule 11]")
            return self.parse_tuple()

        else:
            raise SyntaxError(
                f"Expected an element but got {token.type} ('{token.value}')"
            )


# ============================================================
# BEAUTIFUL OUTPUT FORMATTING
# ============================================================

C = Color

def print_banner():
    """Print the main title banner with watermark."""
    print()
    print(f"  {C.BOLD}{C.CYAN}+{'='*58}+{C.RESET}")
    print(f"  {C.BOLD}{C.CYAN}|{C.RESET}{C.BOLD}{C.WHITE}       PYTHON TUPLE SYNTAX ANALYZER                      {C.RESET}{C.BOLD}{C.CYAN}|{C.RESET}")
    print(f"  {C.BOLD}{C.CYAN}|{C.RESET}{C.DIM}       Compiler Construction Mini Project                {C.RESET}{C.BOLD}{C.CYAN}|{C.RESET}")
    print(f"  {C.BOLD}{C.CYAN}+{'-'*58}+{C.RESET}")
    print(f"  {C.BOLD}{C.CYAN}|{C.RESET}  {C.BOLD}{C.YELLOW}Created by   :{C.RESET} {C.WHITE}23CE051 - Darshan Kachhiya             {C.RESET}  {C.BOLD}{C.CYAN}|{C.RESET}")
    print(f"  {C.BOLD}{C.CYAN}|{C.RESET}  {C.BOLD}{C.YELLOW}Contributed  :{C.RESET} {C.WHITE}23CE050 - Samarth Kachhadiya           {C.RESET}  {C.BOLD}{C.CYAN}|{C.RESET}")
    print(f"  {C.BOLD}{C.CYAN}|{C.RESET}  {C.BOLD}{C.YELLOW}             :{C.RESET} {C.WHITE}23CE059 - Aryan Kotak                  {C.RESET}  {C.BOLD}{C.CYAN}|{C.RESET}")
    print(f"  {C.BOLD}{C.CYAN}+{'='*58}+{C.RESET}")
    print()

def print_section(title, color=C.YELLOW):
    """Print a section header."""
    print()
    print(f"  {C.BOLD}{color}  {'_'*54}{C.RESET}")
    print(f"  {C.BOLD}{color}  {title}{C.RESET}")
    print(f"  {C.BOLD}{color}  {'='*54}{C.RESET}")

def print_token_table(tokens):
    """Print tokens in a nice table format."""
    print(f"\n  {C.BOLD}{C.BLUE}  +-----+----------------+----------------+{C.RESET}")
    print(f"  {C.BOLD}{C.BLUE}  | {C.WHITE}No.{C.BLUE} | {C.WHITE}Token Type{C.BLUE}      | {C.WHITE}Value{C.BLUE}          |{C.RESET}")
    print(f"  {C.BOLD}{C.BLUE}  +-----+----------------+----------------+{C.RESET}")
    for i, tok in enumerate(tokens, 1):
        ttype = tok.type.ljust(14)
        tval = str(tok.value).ljust(14)
        # Color-code token types
        if tok.type == TOKEN_EOF:
            tc = C.DIM
        elif tok.type in (TOKEN_LPAREN, TOKEN_RPAREN):
            tc = C.MAGENTA
        elif tok.type == TOKEN_COMMA:
            tc = C.YELLOW
        elif tok.type == TOKEN_NUMBER:
            tc = C.CYAN
        elif tok.type == TOKEN_STRING:
            tc = C.GREEN
        else:
            tc = C.WHITE
        print(f"  {C.BLUE}  | {C.DIM}{str(i).ljust(3)}{C.RESET}{C.BLUE} | {tc}{ttype}{C.RESET}{C.BLUE} | {tc}{tval}{C.RESET}{C.BLUE} |{C.RESET}")
    print(f"  {C.BOLD}{C.BLUE}  +-----+----------------+----------------+{C.RESET}")


def analyze_tuple(input_string, test_num=None):
    """Tokenize, parse, and display results for a tuple string."""
    label = f"Test #{test_num}" if test_num else "Input"
    print(f"\n  {C.BOLD}{C.WHITE}  .----------------------------------------------------------.{C.RESET}")
    print(f"  {C.BOLD}{C.WHITE}  | {label}: {C.CYAN}{input_string.ljust(48 - len(label))}{C.WHITE}|{C.RESET}")
    print(f"  {C.BOLD}{C.WHITE}  '----------------------------------------------------------'{C.RESET}")

    try:
        # Step 1: Tokenize
        lexer = Lexer(input_string)
        tokens = lexer.tokenize()

        print(f"\n  {C.BOLD}{C.BLUE}  [PHASE 1] Lexical Analysis (Tokenization){C.RESET}")
        print_token_table(tokens)

        # Step 2: Parse
        parser = Parser(tokens)
        result = parser.parse()

        # Step 3: Display derivation
        print(f"\n  {C.BOLD}{C.BLUE}  [PHASE 2] Syntax Analysis (Parsing){C.RESET}")
        print(f"  {C.DIM}  Derivation Steps:{C.RESET}")
        for i, step in enumerate(parser.derivation_steps, 1):
            print(f"    {C.YELLOW}  {i:>2}. {C.WHITE}{step}{C.RESET}")

        # Step 4: Result
        print(f"\n  {C.BOLD}{C.BLUE}  [RESULT]{C.RESET}")
        print(f"    {C.BOLD}{C.GREEN}  +----------------------------------------------+{C.RESET}")
        print(f"    {C.BOLD}{C.GREEN}  |  STATUS : VALID TUPLE                        |{C.RESET}")
        print(f"    {C.BOLD}{C.GREEN}  |  OUTPUT : {C.WHITE}{str(result).ljust(35)}{C.GREEN}|{C.RESET}")
        print(f"    {C.BOLD}{C.GREEN}  |  TYPE   : {C.WHITE}{type(result).__name__.ljust(35)}{C.GREEN}|{C.RESET}")
        print(f"    {C.BOLD}{C.GREEN}  +----------------------------------------------+{C.RESET}")
        return True

    except SyntaxError as e:
        print(f"\n  {C.BOLD}{C.BLUE}  [RESULT]{C.RESET}")
        print(f"    {C.BOLD}{C.RED}  +----------------------------------------------+{C.RESET}")
        print(f"    {C.BOLD}{C.RED}  |  STATUS : INVALID TUPLE                      |{C.RESET}")
        err_msg = str(e)[:35].ljust(35)
        print(f"    {C.BOLD}{C.RED}  |  ERROR  : {C.WHITE}{err_msg}{C.RED}|{C.RESET}")
        print(f"    {C.BOLD}{C.RED}  +----------------------------------------------+{C.RESET}")
        return False


if __name__ == "__main__":
    print_banner()

    # --- Valid Tuples ---
    print_section("VALID TUPLE EXAMPLES", C.GREEN)

    valid_tuples = [
        "()",                          # empty tuple
        "(1,)",                        # single-element tuple
        "(1, 2, 3)",                   # integer tuple
        '("hello", "world")',          # string tuple
        "(1, \"two\", x)",             # mixed types
        "(1, (2, 3), 4)",              # nested tuple
        "((1, 2), (3, 4))",            # tuple of tuples
        "(3.14, 2.71)",                # float tuple
    ]

    valid_passed = 0
    for i, t in enumerate(valid_tuples, 1):
        if analyze_tuple(t, test_num=i):
            valid_passed += 1

    # --- Invalid Tuples ---
    print_section("INVALID TUPLE EXAMPLES", C.RED)

    invalid_tuples = [
        "(1, 2, 3",                    # missing closing paren
        "1, 2, 3)",                    # missing opening paren
        "(,)",                         # comma with no element
    ]

    invalid_passed = 0
    for i, t in enumerate(invalid_tuples, len(valid_tuples) + 1):
        if not analyze_tuple(t, test_num=i):
            invalid_passed += 1

    # --- Summary ---
    total = len(valid_tuples) + len(invalid_tuples)
    print_section("TEST SUMMARY", C.CYAN)
    print(f"\n    {C.GREEN}  Passed (Valid)   : {valid_passed}/{len(valid_tuples)} tests{C.RESET}")
    print(f"    {C.RED}  Passed (Invalid) : {invalid_passed}/{len(invalid_tuples)} tests{C.RESET}")
    print(f"    {C.BOLD}{C.WHITE}  Total            : {valid_passed + invalid_passed}/{total} tests{C.RESET}")
    if valid_passed == len(valid_tuples) and invalid_passed == len(invalid_tuples):
        print(f"    {C.BOLD}{C.GREEN}  All tests passed!{C.RESET}")
    else:
        print(f"    {C.BOLD}{C.RED}  Some tests failed!{C.RESET}")

    # --- Interactive Mode ---
    print()
    print(f"  {C.BOLD}{C.CYAN}+{'='*58}+{C.RESET}")
    print(f"  {C.BOLD}{C.CYAN}|{C.RESET}{C.BOLD}{C.WHITE}  INTERACTIVE MODE                                        {C.RESET}{C.BOLD}{C.CYAN}|{C.RESET}")
    print(f"  {C.BOLD}{C.CYAN}|{C.RESET}{C.DIM}  Type a tuple to analyze, or 'quit' to exit              {C.RESET}{C.BOLD}{C.CYAN}|{C.RESET}")
    print(f"  {C.BOLD}{C.CYAN}+{'='*58}+{C.RESET}")

    while True:
        try:
            user_input = input(f"\n  {C.BOLD}{C.YELLOW}  >> {C.RESET}").strip()
            if user_input.lower() in ('quit', 'exit', 'q'):
                print()
                print(f"  {C.BOLD}{C.CYAN}+{'='*58}+{C.RESET}")
                print(f"  {C.BOLD}{C.CYAN}|{C.RESET}{C.BOLD}{C.WHITE}  Goodbye! Thank you for using Tuple Analyzer        {C.RESET}{C.BOLD}{C.CYAN}|{C.RESET}")
                print(f"  {C.BOLD}{C.CYAN}+{'-'*58}+{C.RESET}")
                print(f"  {C.BOLD}{C.CYAN}|{C.RESET}  {C.BOLD}{C.YELLOW}Created by   :{C.RESET} {C.WHITE}23CE051 - Darshan Kachhiya             {C.RESET}  {C.BOLD}{C.CYAN}|{C.RESET}")
                print(f"  {C.BOLD}{C.CYAN}|{C.RESET}  {C.BOLD}{C.YELLOW}Contributed  :{C.RESET} {C.WHITE}23CE050 - Samarth Kachhadiya           {C.RESET}  {C.BOLD}{C.CYAN}|{C.RESET}")
                print(f"  {C.BOLD}{C.CYAN}|{C.RESET}  {C.BOLD}{C.YELLOW}             :{C.RESET} {C.WHITE}23CE059 - Aryan Kotak                  {C.RESET}  {C.BOLD}{C.CYAN}|{C.RESET}")
                print(f"  {C.BOLD}{C.CYAN}+{'='*58}+{C.RESET}")
                print()
                break
            if user_input:
                analyze_tuple(user_input)
        except (EOFError, KeyboardInterrupt):
            print()
            print(f"  {C.BOLD}{C.CYAN}+{'='*58}+{C.RESET}")
            print(f"  {C.BOLD}{C.CYAN}|{C.RESET}{C.BOLD}{C.WHITE}  Goodbye! Thank you for using Tuple Analyzer        {C.RESET}{C.BOLD}{C.CYAN}|{C.RESET}")
            print(f"  {C.BOLD}{C.CYAN}+{'-'*58}+{C.RESET}")
            print(f"  {C.BOLD}{C.CYAN}|{C.RESET}  {C.BOLD}{C.YELLOW}Created by   :{C.RESET} {C.WHITE}23CE051 - Darshan Kachhiya             {C.RESET}  {C.BOLD}{C.CYAN}|{C.RESET}")
            print(f"  {C.BOLD}{C.CYAN}|{C.RESET}  {C.BOLD}{C.YELLOW}Contributed  :{C.RESET} {C.WHITE}23CE050 - Samarth Kachhadiya           {C.RESET}  {C.BOLD}{C.CYAN}|{C.RESET}")
            print(f"  {C.BOLD}{C.CYAN}|{C.RESET}  {C.BOLD}{C.YELLOW}             :{C.RESET} {C.WHITE}23CE059 - Aryan Kotak                  {C.RESET}  {C.BOLD}{C.CYAN}|{C.RESET}")
            print(f"  {C.BOLD}{C.CYAN}+{'='*58}+{C.RESET}")
            print()
            break
