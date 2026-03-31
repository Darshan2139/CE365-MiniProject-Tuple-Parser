/*
 * Tuple Parser (YACC)
 */

%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define RESET   "\033[0m"
#define BOLD    "\033[1m"
#define RED     "\033[91m"
#define YELLOW  "\033[93m"

void yyerror(const char *s);
int yylex(void);
%}

%union {
    char *sval;
}

%token LPAREN RPAREN COMMA
%token <sval> NUMBER STRING IDENTIFIER

%%

input:
    tuple '\n'
    {
        printf("         " YELLOW "REDUCE" RESET "  S -> TUPLE\n");
        YYACCEPT;
    }
;

/* ---------- TUPLE ---------- */
tuple:
      LPAREN RPAREN
        { printf("         " YELLOW "REDUCE" RESET "  TUPLE -> ()\n"); }

    | LPAREN element_list RPAREN
        { printf("         " YELLOW "REDUCE" RESET "  TUPLE -> ( ELEMENT_LIST )\n"); }

    | LPAREN element_list COMMA RPAREN
        { printf("         " YELLOW "REDUCE" RESET "  TUPLE -> ( ELEMENT_LIST , )\n"); }
;

/* ---------- ELEMENT LIST ---------- */
element_list:
      element
        { printf("         " YELLOW "REDUCE" RESET "  ELEMENT_LIST -> ELEMENT\n"); }

    | element_list COMMA element
        { printf("         " YELLOW "REDUCE" RESET "  ELEMENT_LIST -> ELEMENT_LIST , ELEMENT\n"); }
;

/* ---------- ELEMENT ---------- */
element:
      NUMBER
        {
            printf("         " YELLOW "REDUCE" RESET "  ELEMENT -> NUMBER (%s)\n", $1);
            free($1);
        }

    | STRING
        {
            printf("         " YELLOW "REDUCE" RESET "  ELEMENT -> STRING (%s)\n", $1);
            free($1);
        }

    | IDENTIFIER
        {
            printf("         " YELLOW "REDUCE" RESET "  ELEMENT -> IDENTIFIER (%s)\n", $1);
            free($1);
        }

    | tuple
        {
            printf("         " YELLOW "REDUCE" RESET "  ELEMENT -> NESTED_TUPLE\n");
        }
;

%%

void yyerror(const char *s) {
    printf("\n----------------------------------------\n");
    printf("STATUS : INVALID TUPLE\n");
    printf("ERROR  : %s\n", s);
    printf("----------------------------------------\n");
}

int main() {
    printf("\n========================================\n");
    printf("   PYTHON TUPLE SYNTAX ANALYZER\n");
    printf("========================================\n");

    printf("\nEnter a tuple expression:\n>> ");

    int result = yyparse();

    printf("\n----------------------------------------\n");

    if (result == 0) {
        printf("STATUS : VALID TUPLE\n");
    }

    printf("----------------------------------------\n");

    return 0;
}