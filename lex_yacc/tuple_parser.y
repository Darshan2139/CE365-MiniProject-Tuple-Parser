/*
 * Compiler Construction Mini Project
 * Topic: Tuple Creation in Python
 * File: YACC specification for tuple syntax analysis
 *
 * This parser implements the CFG for Python tuple creation:
 *   S            -> TUPLE
 *   TUPLE        -> ( ELEMENTS ) | ( ) | ( ELEMENT , )
 *   ELEMENTS     -> ELEMENT | ELEMENTS , ELEMENT
 *   ELEMENT      -> NUMBER | STRING | IDENTIFIER | NESTED_TUPLE
 *   NESTED_TUPLE -> TUPLE
 */

%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ANSI color codes */
#define RESET   "\033[0m"
#define BOLD    "\033[1m"
#define DIM     "\033[2m"
#define RED     "\033[91m"
#define GREEN   "\033[92m"
#define YELLOW  "\033[93m"
#define BLUE    "\033[94m"
#define MAGENTA "\033[95m"
#define CYAN    "\033[96m"
#define WHITE   "\033[97m"

/* Function declarations */
void yyerror(const char *s);
int yylex(void);
%}

/* Token value type */
%union {
    char *sval;
}

/* Terminal tokens from lexer */
%token LPAREN RPAREN COMMA
%token <sval> NUMBER STRING IDENTIFIER

%%

/* Rule 1: S -> TUPLE (start symbol) */
input:
    tuple   {
        printf("         " YELLOW "REDUCE" RESET "  S -> TUPLE" DIM "                     [Rule 1]" RESET "\n");
    }
    ;

/* Rules 2-4: TUPLE productions */
tuple:
      LPAREN RPAREN
        {
            printf("         " YELLOW "REDUCE" RESET "  TUPLE -> " MAGENTA "(" RESET " " MAGENTA ")" RESET DIM "                   [Rule 3]" RESET "\n");
        }

    | LPAREN elements COMMA RPAREN
        {
            printf("         " YELLOW "REDUCE" RESET "  TUPLE -> " MAGENTA "(" RESET " ELEMENTS " YELLOW "," RESET " " MAGENTA ")" RESET DIM "        [Rule 4]" RESET "\n");
        }

    | LPAREN elements RPAREN
        {
            printf("         " YELLOW "REDUCE" RESET "  TUPLE -> " MAGENTA "(" RESET " ELEMENTS " MAGENTA ")" RESET DIM "          [Rule 2]" RESET "\n");
        }
    ;

/* Rules 5-6: ELEMENTS productions */
elements:
      element
        {
            printf("         " YELLOW "REDUCE" RESET "  ELEMENTS -> ELEMENT" DIM "            [Rule 5]" RESET "\n");
        }

    | elements COMMA element
        {
            printf("         " YELLOW "REDUCE" RESET "  ELEMENTS -> ELEMENTS " YELLOW "," RESET " ELEMENT" DIM " [Rule 6]" RESET "\n");
        }
    ;

/* Rules 7-10: ELEMENT productions */
element:
      NUMBER
        {
            printf("         " YELLOW "REDUCE" RESET "  ELEMENT -> " CYAN "NUMBER" RESET " (" CYAN "%s" RESET ")" DIM "         [Rule 7]" RESET "\n", $1);
            free($1);
        }

    | STRING
        {
            printf("         " YELLOW "REDUCE" RESET "  ELEMENT -> " GREEN "STRING" RESET " (" GREEN "%s" RESET ")" DIM "    [Rule 8]" RESET "\n", $1);
            free($1);
        }

    | IDENTIFIER
        {
            printf("         " YELLOW "REDUCE" RESET "  ELEMENT -> " WHITE "IDENT" RESET " (" WHITE "%s" RESET ")" DIM "       [Rule 9]" RESET "\n", $1);
            free($1);
        }

    | nested_tuple
        {
            printf("         " YELLOW "REDUCE" RESET "  ELEMENT -> NESTED_TUPLE" DIM "        [Rule 10]" RESET "\n");
        }
    ;

/* Rule 11: NESTED_TUPLE -> TUPLE */
nested_tuple:
      tuple
        {
            printf("         " YELLOW "REDUCE" RESET "  NESTED_TUPLE -> TUPLE" DIM "         [Rule 11]" RESET "\n");
        }
    ;

%%

/* Error handler */
void yyerror(const char *s) {
    printf("\n");
    printf("  " BOLD BLUE "  [RESULT]" RESET "\n");
    printf("    " BOLD RED "  +--------------------------------------------------+" RESET "\n");
    printf("    " BOLD RED "  |                                                  |" RESET "\n");
    printf("    " BOLD RED "  |   STATUS :  INVALID TUPLE                        |" RESET "\n");
    printf("    " BOLD RED "  |   ERROR  :  %-37s|" RESET "\n", s);
    printf("    " BOLD RED "  |                                                  |" RESET "\n");
    printf("    " BOLD RED "  +--------------------------------------------------+" RESET "\n");
}

/* Main function */
int main() {
    /* Banner */
    printf("\n");
    printf("  " BOLD CYAN "  +======================================================+" RESET "\n");
    printf("  " BOLD CYAN "  |" RESET BOLD WHITE "    PYTHON TUPLE SYNTAX ANALYZER  (Lex & YACC)       " RESET BOLD CYAN "|" RESET "\n");
    printf("  " BOLD CYAN "  |" RESET DIM "    Compiler Construction Mini Project               " RESET BOLD CYAN "|" RESET "\n");
    printf("  " BOLD CYAN "  +------------------------------------------------------+" RESET "\n");
    printf("  " BOLD CYAN "  |" RESET "  " BOLD YELLOW "Created by   :" RESET " " WHITE "23CE051 - Darshan Kachhiya             " RESET "  " BOLD CYAN "|" RESET "\n");
    printf("  " BOLD CYAN "  |" RESET "  " BOLD YELLOW "Contributed  :" RESET " " WHITE "23CE050 - Samarth Kachhadiya           " RESET "  " BOLD CYAN "|" RESET "\n");
    printf("  " BOLD CYAN "  |" RESET "  " BOLD YELLOW "             :" RESET " " WHITE "23CE059 - Aryan Kotak                  " RESET "  " BOLD CYAN "|" RESET "\n");
    printf("  " BOLD CYAN "  +======================================================+" RESET "\n");
    printf("\n");

    /* Prompt */
    printf("  " BOLD YELLOW "  Enter a tuple expression and press Enter:" RESET "\n");
    printf("  " DIM "  (Press Ctrl+D on macOS / Ctrl+Z+Enter on Windows)" RESET "\n\n");
    printf("  " BOLD YELLOW "  >> " RESET);
    fflush(stdout);

    /* Parse trace header */
    printf("\n\n");
    printf("  " BOLD BLUE "  [PARSE TRACE]" RESET " " DIM "(SCAN = token read, REDUCE = grammar rule applied)" RESET "\n");
    printf("  " BLUE "  ----------------------------------------------------------" RESET "\n");

    /* Parse the input */
    int result = yyparse();

    /* Footer */
    printf("  " BLUE "  ----------------------------------------------------------" RESET "\n");

    /* Result */
    printf("\n");
    if (result == 0) {
        printf("  " BOLD BLUE "  [RESULT]" RESET "\n");
        printf("    " BOLD GREEN "  +--------------------------------------------------+" RESET "\n");
        printf("    " BOLD GREEN "  |                                                  |" RESET "\n");
        printf("    " BOLD GREEN "  |   STATUS :  VALID TUPLE                          |" RESET "\n");
        printf("    " BOLD GREEN "  |   All tokens recognized. Grammar rules matched.  |" RESET "\n");
        printf("    " BOLD GREEN "  |                                                  |" RESET "\n");
        printf("    " BOLD GREEN "  +--------------------------------------------------+" RESET "\n");
        printf("\n  " BOLD GREEN "  Parsing completed successfully." RESET "\n");
    } else {
        printf("\n  " BOLD RED "  Parsing failed." RESET "\n");
    }

    printf("\n  " BOLD CYAN "  +======================================================+" RESET "\n");
    printf("  " BOLD CYAN "  |" RESET BOLD WHITE "  Goodbye! Thank you for using Tuple Analyzer        " RESET BOLD CYAN "|" RESET "\n");
    printf("  " BOLD CYAN "  +------------------------------------------------------+" RESET "\n");
    printf("  " BOLD CYAN "  |" RESET "  " BOLD YELLOW "Created by   :" RESET " " WHITE "23CE051 - Darshan Kachhiya             " RESET "  " BOLD CYAN "|" RESET "\n");
    printf("  " BOLD CYAN "  |" RESET "  " BOLD YELLOW "Contributed  :" RESET " " WHITE "23CE050 - Samarth Kachhadiya           " RESET "  " BOLD CYAN "|" RESET "\n");
    printf("  " BOLD CYAN "  |" RESET "  " BOLD YELLOW "             :" RESET " " WHITE "23CE059 - Aryan Kotak                  " RESET "  " BOLD CYAN "|" RESET "\n");
    printf("  " BOLD CYAN "  +======================================================+" RESET "\n\n");
    return result;
}
