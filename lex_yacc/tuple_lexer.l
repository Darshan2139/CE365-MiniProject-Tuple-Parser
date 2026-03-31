/*
 * Tuple Lexer (Flex)
 */

%{
#include "tuple_parser.tab.h"
#include <stdio.h>
#include <string.h>

int token_count = 0;
%}

%option noyywrap

%%

[ \t\r]+      { /* ignore spaces */ }

"(" {
    token_count++;
    printf("     %d.  SCAN   LPAREN       -> '('\n", token_count);
    return LPAREN;
}

")" {
    token_count++;
    printf("     %d.  SCAN   RPAREN       -> ')'\n", token_count);
    return RPAREN;
}

"," {
    token_count++;
    printf("     %d.  SCAN   COMMA        -> ','\n", token_count);
    return COMMA;
}

-?[0-9]+(\.[0-9]+)? {
    token_count++;
    printf("     %d.  SCAN   NUMBER       -> '%s'\n", token_count, yytext);
    yylval.sval = strdup(yytext);
    return NUMBER;
}

\"[^\"]*\" {
    token_count++;
    printf("     %d.  SCAN   STRING       -> %s\n", token_count, yytext);
    yylval.sval = strdup(yytext);
    return STRING;
}

[a-zA-Z_][a-zA-Z0-9_]* {
    token_count++;
    printf("     %d.  SCAN   IDENTIFIER   -> '%s'\n", token_count, yytext);
    yylval.sval = strdup(yytext);
    return IDENTIFIER;
}

\n { return '\n'; }

. {
    printf("Unexpected character: %s\n", yytext);
}

%%