/*
 * Compiler Construction Mini Project
 * Topic: Tuple Creation in Python
 * File: Lex specification for tuple tokenization
 */

%{
#include "y.tab.h"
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

int token_count = 0;
%}

%option noyywrap

%%

[ \t\n\r]+          { /* Skip whitespace */ }

"("                 {
                        token_count++;
                        printf("    " DIM "%2d." RESET "  " BLUE "SCAN " RESET "  " MAGENTA "LPAREN" RESET "       -> " MAGENTA "'('" RESET "\n", token_count);
                        return LPAREN;
                    }

")"                 {
                        token_count++;
                        printf("    " DIM "%2d." RESET "  " BLUE "SCAN " RESET "  " MAGENTA "RPAREN" RESET "       -> " MAGENTA "')'" RESET "\n", token_count);
                        return RPAREN;
                    }

","                 {
                        token_count++;
                        printf("    " DIM "%2d." RESET "  " BLUE "SCAN " RESET "  " YELLOW "COMMA" RESET "        -> " YELLOW "','" RESET "\n", token_count);
                        return COMMA;
                    }

-?[0-9]+(\.[0-9]+)?  {
                        token_count++;
                        printf("    " DIM "%2d." RESET "  " BLUE "SCAN " RESET "  " CYAN "NUMBER" RESET "       -> " CYAN "'%s'" RESET "\n", token_count, yytext);
                        yylval.sval = strdup(yytext);
                        return NUMBER;
                      }

\"[^\"]*\"          {
                        token_count++;
                        printf("    " DIM "%2d." RESET "  " BLUE "SCAN " RESET "  " GREEN "STRING" RESET "       -> " GREEN "%s" RESET "\n", token_count, yytext);
                        yylval.sval = strdup(yytext);
                        return STRING;
                    }

\'[^\']*\'          {
                        token_count++;
                        printf("    " DIM "%2d." RESET "  " BLUE "SCAN " RESET "  " GREEN "STRING" RESET "       -> " GREEN "%s" RESET "\n", token_count, yytext);
                        yylval.sval = strdup(yytext);
                        return STRING;
                    }

[a-zA-Z_][a-zA-Z0-9_]*  {
                            token_count++;
                            printf("    " DIM "%2d." RESET "  " BLUE "SCAN " RESET "  " WHITE "IDENTIFIER" RESET "   -> " WHITE "'%s'" RESET "\n", token_count, yytext);
                            yylval.sval = strdup(yytext);
                            return IDENTIFIER;
                         }

.                   {
                        printf("    " RED "??   ERROR  Unexpected character '%s'" RESET "\n", yytext);
                        return yytext[0];
                    }

%%
