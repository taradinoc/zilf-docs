[← Back to Main Index](./index.md)

# ZILF Cookbook
---

## Language Fundamentals

### RuleComments
```zil
;"This string is ignored by the reader as a comment."
<SETG A 1> ;"Inline comment"
```


### RuleNamingPrefixes
```zil
,W?TAKE      ; Vocabulary address of "take"
,P?ACTION    ; Property number of ACTION
,ST?TAKE     ; Syntax table constant for TAKE
```


### RuleNumericLiterals
```zil
616         ; Decimal FIX
*3777*      ; Octal FIX
#2 10110111 ; Binary FIX
```


## Core Functions

### *
```zil
<* 2 3 4>  ;  24
```


### +
```zil
<+ 2 3 4>  ;  9
```


### -
```zil
<- 8 3 4>  ;  1
<- 5>  ;  -5
```


### 0?
```zil
<0? <- 1 1>>  ;  TRUE
```


### 1?
```zil
<1? <- 2 1>>  ;  TRUE
```


### ==?
```zil
<SET X 1>
<==? .X 1>  ;  True
<SET X (1 2 3)>
<==? .X (1 2 3)>  ;  False
<==? "Hello" "Hello">  ;  True (in ZILF, unlike classic MDL)
```


### =?
```zil
<=? 1 1>  ;  TRUE
<=? 1 2 1>  ;  TRUE
```


### ADD-TELL-TOKENS
```zil
;  Example (zillib 0.9 tokens)
<ADD-TELL-TOKENS
    T *                  <PRINT-DEF .X>
    A *                  <PRINT-INDEF .X>
    CT *                 <PRINT-CDEF .X>
    CA *                 <PRINT-CINDEF .X>
    NOUN-PHRASE *        <PRINT-NOUN-PHRASE .X>
    OBJSPEC *            <PRINT-OBJSPEC .X>
    SYNTAX-LINE *        <PRINT-SYNTAX-LINE .X>
    WORD *               <PRINT-WORD .X>
    MATCHING-WORD * * *  <PRINT-MATCHING-WORD .X .Y .Z>>
```


### AGAIN
```zil
;  MDL example with automatic PROG activation
<DEFINE TEST-AUTO-ACT ()
    <PROG ((X 0))
        <SET X <+ .X 1>>
        <PRIN1 .X>
        <COND (<=? .X 5> <RETURN T>)>
        <AGAIN>>>

;  Z-code example restarting a ROUTINE (X keeps value without default)
<ROUTINE TEST-AGAIN-1 ("AUX" X)
    <SET X <+ .X 1>>
    <TELL N .X " ">
    <COND (<=? .X 5> <RETURN>)>
    <AGAIN>>
;  <TEST-AGAIN-1>  ;  "1 2 3 4 5"

;  Z-code example restarting a named BIND block
<ROUTINE TEST-AGAIN-3 ()
    <BIND ACT1 ((X 0))
        <SET X <+ .X 1>>
        <TELL N .X " ">
        <COND (<=? .X 5> <RETURN>)>
        <AGAIN .ACT1>>>
```


### AND
```zil
<AND <=? 1 1> <N=? 1 2>>  ;  True
<AND <=? 1 2> <SET X 2>>  ;  X never set to 2 because first predicate evaluates to false
<SET X <AND 1 2 3 0 4>>  ;  X is set to 4 (outside routine in MDL) or 0 (inside routine in Z-code)
<SET X <AND 1 2 3 <> 4>>  ;  X is set to #FALSE
<SET X <AND 1 4 3 2>>  ;  X is set to 2
```


### AND?
```zil
<AND? <=? 1 1> <N=? 1 2>>  ;  True
<AND? <=? 1 2> <SET X 2>>  ;  X is set to 2 because all expressions are evaluated
```


### ANDB
```zil
<ANDB 33 96>  ;  32
<ANDB 33 96 64>  ;  0
```


### APPLICABLE?
```zil
<DEFINE SQR (X) <* .X .X>>
<APPLICABLE? ,SQR>  ;  True
```


### APPLY
```zil
<GLOBAL MYROUTINES <LTABLE ROUTINE1 ROUTINE2>>
...
<APPLY <GET ,MYROUTINES 1> .X>  ;  <ROUTINE1 .X>
<APPLY <GET ,MYROUTINES 2> .X>  ;  <ROUTINE2 .X>
<APPLY <GETP .OBJECT ,P?ACTION>>  ;  Call ACTION-routine on OBJECT
```


### APPLYTYPE
```zil
<NEWTYPE WINNER LIST>
<APPLYTYPE WINNER>  ;  #FALSE
<APPLYTYPE WINNER <FUNCTION (W "TUPLE" T) (!.W !.T)>>
<#WINNER (A B C) <+ 1 2> q>  ;  (A B C 3 q)
```


### ASCII
```zil
<ASCII !\A>  ;  65
<ASCII 65>  ;  !\A
```


### ASSIGNED?
```zil
<ROUTINE TEST("OPT" X)
<COND (<ASSIGNED? X>
  <TELL "X is assigned." CR>
)
(ELSE
  <TELL "X is not assigned." CR>
)>
>

<TEST>  ;  X is not assigned.
<TEST 1>  ; X is assigned.
```


### ASSOCIATIONS
```zil
;  Put all ASOCs in a LIST
<PROG ((A <ASSOCIATIONS>))
    <COND (<NOT .A> '())
          (T (.A !<MAPF ,LIST
              <FUNCTION () <COND (<SET A <NEXT .A>> .A)
                                 (T <MAPSTOP>)>>>))>>
```


### ATOM
```zil
<ATOM "FOO">  ;  FOO!-#FALSE ()
<==? <ATOM "FOO"> <ATOM "FOO">>  ;  #FALSE
```


### AVALUE
```zil
<DEFINE LAST-ASOC ()
    <REPEAT ((A <ASSOCIATIONS>))
        <COND (<=? .A <>> <RETURN <>>)
        (<=? <NEXT .A> <>> <RETURN .A>)>
    <SET A <NEXT .A>>>>
<PUTPROP NEW-ASOC TEXT "Hello, world!">
<SET A <LAST-ASOC>>
<AVALUE .A>  ;  "Hello, world!"
```


### BACK
```zil
<GLOBAL TBL1 <TABLE 1 2 3 4>>  ;  TBL1 = [1 2 3 4]
<GLOBAL TBL2 <REST ,TBL1 4>>  ;  TBL2 = [3 4] Move 4 because WORD-table!
<SETG TBL2 <BACK ,TBL2 2>>  ;  TBL2 = [2 3 4]
```


### BEGIN-SEGMENT
```zil
; From The Abyss
<BEGIN-SEGMENT 0>
; Code
<END-SEGMENT>

; From Shogun
<BEGIN-SEGMENT RECORD>
; Code
<END-SEGMENT>
```


### BIND
```zil
<BIND ((X 1)) #DECL ((X) FIX)  
<BIND ((X 2)) <PRIN1 .X>> <PRIN1 .X>>  ;  "21"

<DEFINE TEST-BIND-AS-REPEAT () 
    <PRINC "START "> 
    <BIND ACT ((X 0)) 
        <SET X <+ .X 1>> 
        <PRIN1 .X> 
        <COND (<=? .X 3> <RETURN T .ACT>)>  ;  "--> exit block"
        <AGAIN .ACT>  ;  "--> repeat"
    >
    <PRINC " END">
>
<TEST-BIND-AS-REPEAT>  ;  "START 123 END"
```


### BLOCK
```zil
<SETG FOO 111>
<SET BAR 222>
<DEFINE TEST-BLOCK () <PRINT "OUTSIDE BLOCK">>
<BLOCK (<MOBLIST NEW-OBLIST> <ROOT>)>
<SETG FOO 333>
<SET BAR 444>
<DEFINE TEST-BLOCK () <PRINT "INSIDE BLOCK">>
<GVAL FOO>  ;  333
<LVAL BAR>  ;  444 
<TEST-BLOCK>  ;  "INSIDE BLOCK"
<ENDBLOCK>
<GVAL FOO>  ;  111
<LVAL BAR>  ;  222
<TEST-BLOCK>  ;  "OUTSIDE BLOCK"
```


### BOUND?
```zil
<SET X 42>
<ASSIGNED? X>  ;  True
<BOUND? X>  ;  True
<UNASSIGN X>
<ASSIGNED? X>  ;  False
<BOUND? X>  ;  True
```


### BYTE
```zil
<BYTE 42>  ;  #BYTE 42
#BYTE 42  ;  #BYTE 42
<CHTYPE 42 BYTE>  ;  #BYTE 42
```


### CHECK-VERSION?
```zil
<VERSION XZIP>
<CHECK-VERSION? ZIP>  ;  #FALSE
<CHECK-VERSION? 5>  ;  T
```


### CHRSET
```zil
;"    1         2         3
67890123456789012345678901
zyxwvutsrqponmlkjihgfedcba
 z=6   i=23  l=20
1 00110 10111 10100"

<VERSION 5>

<CHRSET 0 "zyxwvutsrqponmlkjihgfedcba">
<CONSTANT ENCODED-TEXT <TABLE #2 1001101011110100>>
<CONSTANT MYTEXT "zil">

<ROUTINE GO () <TEST-CHRSET>>

<ROUTINE TEST-CHRSET ()
    <PRINTB ,ENCODED-TEXT> <CRLF>
    <PRINT ,MYTEXT> <CRLF>
    <PRINTN <GET ,ENCODED-TEXT 0>> <CRLF>
    <PRINTN <GET <* 4 ,MYTEXT> 0>> <CRLF> ;"Multiply by 4 to get packed address in v 5."
    <PRINTN <- <GET <* 4 ,MYTEXT> 0> <GET ,ENCODED-TEXT 0>>>
    <CRLF>>

;  Expected output
;  zil
;  zil
;  -25868
;  -25868
;  0
```


### CHTYPE
```zil
<CHTYPE !\A FIX>  ;  65
#FIX !\A  ;  65
```


### COMPILATION-FLAG
```zil
<COMPILATION-FLAG MYFLAG>
<COMPILATION-FLAG-VALUE MYFLAG>  ;  T
<COMPILATION-FLAG “MYFLAG” 123>
<COMPILATION-FLAG-VALUE MYFLAG>  ;  123
```


### COMPILATION-FLAG-DEFAULT
```zil
<COMPILATION-FLAG-DEFAULT MYFLAG T>
<COMPILATION-FLAG-VALUE MYFLAG>  ;  T 
<COMPILATION-FLAG “MYFLAG” 123>
<COMPILATION-FLAG-VALUE MYFLAG>  ;  123 
<COMPILATION-FLAG-DEFAULT MYFLAG T>
<COMPILATION-FLAG-VALUE MYFLAG>  ;  123
```


### COMPILATION-FLAG-VALUE
```zil
<COMPILATION-FLAG MYFLAG 123>
<COMPILATION-FLAG-VALUE MYFLAG>  ;  123
<COMPILATION-FLAG-VALUE ASDFGHJKL>  ;  #FALSE
```


### COND
```zil
;  SWITCH style
<COND
  (<=? .SWITCH 1>
    <TELL "Variable SWITCH = 1" CR>)
  (<=? .SWITCH 2>
    <TELL "Variable SWITCH = 2" CR>)
  (<=? .SWITCH 3>
    <TELL "Variable SWITCH = 3" CR>)
  (T
    <TELL "Variable SWITCH not in (1 2 3)" CR>)
>

;  IF-THEN-ELSE style

<COND (<AND <=? 1 1> <=? 2 2>>
  <TELL "THEN <...>" CR>
)
  (ELSE  ;  "Or T"
  <TELL "ELSE <...>" CR>
)>

;  COND evaluates each condition in turn and executes the expressions directly after the first condition that evaluates to true. ELSE is an alias for T so if the first condition is false the second is always true and is executed.

;  Note that only one of the (conditions expressions …)is executed, the conditions after a condition that evaluates to true is skipped.

<COND
  (T
    <TELL "Variable SWITCH not in (1 2 3)" CR>)
  (<=? .SWITCH 1>
    <TELL "Variable SWITCH = 1" CR>)
  (<=? .SWITCH 2>
    <TELL "Variable SWITCH = 2" CR>)
  (<=? .SWITCH 3>
    <TELL "Variable SWITCH = 3" CR>)
>

;  In this case conditions for 1, 2 & 3 is never executed and should result in a compiler warning.
<COND
  (T
    <TELL "Variable SWITCH not in (1 2 3)" CR>)
  (<=? .SWITCH 1>
    <TELL "Variable SWITCH = 1" CR>)
  (<=? .SWITCH 2>
    <TELL "Variable SWITCH = 2" CR>)
  (<=? .SWITCH 3>
    <TELL "Variable SWITCH = 3" CR>)
>
```


### CONS
```zil
<CONS 1 (2 3)>  ;  (1 2 3)
<SET S1 (!\B !\C)>
<SET S2 <CONS !\A .S1>>
<PUT .S1 2 !\D>
.S2  ;  (!\A !\B !\D)
```


### CONSTANT
```zil
<CONSTANT MSG-CANT-DO-THAT "You can't do that!">
...
<TELL ,MSG-CANT-DO-THAT CR>
```


### CRLF
```zil
<CRLF>  ;  "Moves cursor to position 1 on new line"
```


### DECL-CHECK
```zil
<DECL-CHECK <>>
<GDECL (FOO) FIX>
<SETG FOO <>>  ;  Ok!
<DECL-CHECK T>
<SETG FOO <>>  ;  Error
```


### DECL?
```zil
;  Simple DECL
<DECL? 1 FIX>  ;  T
<DECL? "hi" STRING>  ;  T
<DECL? FOO STRING>  ;  #FALSE

;  OR DECL
<DECL? 1 '<OR FIX FALSE>>  ;  T
<DECL? "hi" '<OR VECTOR STRING>>  ;  T
<DECL? FOO '<OR STRING FIX>>  ;  #FALSE

;  Structure DECL
<DECL? '(1) '<LIST FIX>  ;  T
<DECL? '(1) '<LIST ATOM>>  ;  #FALSE
<DECL? '<1> '<LIST FIX>>  ;  #FALSE
<DECL? '<1> '<<OR FORM LIST> FIX>>  ;  T
<DECL? '<1> '<<OR <PRIMTYPE LIST> <PRIMTYPE STRING>> FIX>>  ;  T
<DECL? '(1) '<<PRIMTYPE LIST> FIX>>  ;  T
<DECL? '<1> '<<PRIMTYPE LIST> FIX>>  ;  T

;  NTH DECL
<DECL? '["hi" 456 789 1011] '<VECTOR STRING [4 FIX]>>  ;  #FALSE
<DECL? '["hi" 456 789 1011] '<VECTOR STRING [3 FIX]>>  ;  T
<DECL? '["hi" 456 789 1011] '<VECTOR [3 FIX]>>  ;  #FALSE
<DECL? '["hi" 456 789 1011] '<VECTOR STRING [2 FIX]>>  ;  T
<DECL? '["hi" 456 789 1011] '<VECTOR STRING [2 FIX] FIX>>  ;  T
<DECL? '["hi" 456 789 1011] '<VECTOR STRING [2 FIX] ATOM>>  ;  #FALSE
<DECL? '(1 MONEY 2 SHOW 3 READY 4 GO) '<LIST [4 FIX ATOM]>>  ;  T
<DECL? '(1 MONEY 2 SHOW 3 READY 4 GO) '<LIST [4 FIX]>>  ;  #FALSE
<DECL? '(1 MONEY 2 SHOW 3 READY 4 GO)
    '<LIST [3 FIX ATOM] FIX ATOM>>  ;  T
<DECL? '(1 MONEY 2 SHOW 3 READY 4 GO) '<LIST [3 FIX ATOM]>>  ;  T

;  REST DECL
<DECL? '["hi" 456 789 1011] '<VECTOR STRING FIX [REST FIX]>>  ;  T
<DECL? '(FOO BAR) '<LIST STRING [REST FIX]>>  ;  #FALSE
<DECL? '(FOO BAR) '<LIST ATOM [REST FIX]>>  ;  #FALSE
<DECL? '(FOO BAR) '<LIST ATOM ATOM [REST FIX]>>  ;  T

;  OPT DECL
<DECL? '(FOO BAR) '<LIST [OPT FIX FIX] [REST ATOM]>>  ;  T
<DECL? '(1 FOO BAR) '<LIST [OPT FIX FIX] [REST ATOM]>>  ;  T
<DECL? '(1 2 FOO BAR) '<LIST [OPT FIX] [REST ATOM]>>  ;  #FALSE
<DECL? '(1 2 FOO BAR) '<LIST [OPT FIX FIX] [REST ATOM]>>  ;  T
<DECL? '(1 2) '<LIST [OPT FIX FIX] [REST ATOM]>>  ;  T
 
;  QUOTE DECL
<DECL? FOO ''FOO>  ;  T
<DECL? FOO ''BAR>  ;  #FALSE
<DECL? '<OR FIX FALSE> ''<OR FIX FALSE>>  ;  T
<DECL? 123 ''<OR FIX FALSE>>  ;  #FALSE

;  Segment DECL
<DECL? '(1 2 3) '<LIST FIX FIX>>  ;  T
<DECL? '(1 2 3) '!<LIST FIX FIX>>  ;  #FALSE
<DECL? '(1 2) '!<LIST FIX FIX>>  ;  T
<DECL? '(1 2) '!<LIST [REST FIX FIX]>>  ;  T
<DECL? '(1 2 3) '!<LIST [REST FIX FIX]>>  ;  #FALSE
<DECL? '(1 2 3 4) '!<LIST [REST FIX FIX]>>  ;  T

;  LVAL/GVAL DECL
<DECL? '.X LVAL>  ;  T
<DECL? '.X GVAL>  ;  #FALSE
<DECL? ',X GVAL>  ;  T
<DECL? ',X LVAL>  ;  #FALSE
<DECL? '.X '<PRIMTYPE ATOM>>  ;  T
<DECL? ',X '<PRIMTYPE ATOM>>  ;  T
```


### DEFAULT-DEFINITION
```zil
<ROUTINE MY-ROUTINE ()  
    <TELL "Original version of MY-ROUTINE" CR> 
> 
<SET REDEFINE T> 
    <ROUTINE MY-ROUTINE ()  
        <TELL "Replaced version of MY-ROUTINE" CR> 
    > 
<SET REDEFINE <>> 
<MY-ROUTINE>  ;  "Replaced version of MY-ROUTINE"
```


### DEFINE
```zil
<DEFINE MYADD (X1 X2) <+ .X1 .X2>>
<MYADD 4 5>  ;  9
<DEFINE SQUARE (X) <* .X .X>>
<SQUARE 5>  ;  25
<DEFINE POWER-TO ACT (X "OPT" (Y 2)) 
    <COND (<=? .Y 0> <RETURN 1 .ACT>)> 
    <REPEAT ((Z 1)(I 0)) 
        <SET Z <* .Z .X>> 
        <SET I <+ .I 1>> 
        <COND (<=? .I .Y> <RETURN .Z>)> 
    > 
> 
<POWER-TO 2 3>  ;  8
<POWER-TO 3 4>  ;  81
<POWER-TO 3 0>  ;  1
```


### DEFINE-GLOBALS
```zil
;  From Bureaucracy
<DEFINE-GLOBALS COMPUTER-GLOBALS
    (LAST-LINE-USED:FIX BYTE 0)
    (TIMES-THROUGH-LOOP:FIX BYTE 0)
    (FILES-ON-SCREEN? BYTE <>)
    (TELECOM? BYTE <>)
    (EXITED-ALREADY? BYTE <>)
    (COMPUTER-DEAD? BYTE <>)
    (COMP-X:FIX BYTE 0)
    (COMP-Y:FIX BYTE 0)
    (CURRENT-TARGET-NAME <>)  ;  "String for interrupt messages"
    (REAL-TARGET-NAME <>)  ; "LTABLE for looking stuff up in directory"
    (REMAINING-TARGET-TURNS:FIX BYTE 0)  ;  "Turns left until this one's done"
    (LINES-TO-NEXT-TARGET:FIX BYTE 0)  ;  "Lines to output before select next target"
    (TERMINATE-CURRENT:FIX BYTE 0)  ;  "Lines to output before terminating this one"
    (COMMANDS-SINCE-START:FIX BYTE 0)  ;  "Command lines read since target started"
    (DIE-ON-NEXT-COMMAND BYTE <>)  ;  "To avoid hair of faking non-local return"
    (WILL-WIN? BYTE <>)  ;  "True if killed computer"
    (FERROR-ACTIVE? BYTE <>)>
```


### DEFINITIONS
```zil
;"Define PACKAGE" 
<REMOVE ANSWER> ;"Secure that ATOM not on any OBLIST"  
<DEFINITIONS "FOO"> 
<SETG ANSWER 42> 
<END-DEFINITIONS> 

<TYPE? <GETPROP FOO!-PACKAGE OBLIST> OBLIST>  ;  OBLIST
<GASSIGNED? ANSWER>  ;  #FALSE
<GASSIGNED? ANSWER!-FOO!-PACKAGE>  ;  T
,ANSWER!-FOO!-PACKAGE  ;  42

<REMOVE ANSWER> ;"Secure that ATOM not on any OBLIST"
<INCLUDE "FOO">
,ANSWER  ;  42
```


### DEFMAC
```zil
<DEFMAC INC (ATM "OPTIONAL" (N 1))
    <FORM SET .ATM 
        <FORM + <FORM LVAL .ATM> .N>>>
<SET X 1>
<INC X 2>  ;  3
<EXPAND '<INC X 2>>  ;  <SET X <+ .X 2>>
```


### DEFSTRUCT
```zil
<DEFSTRUCT BOOK LIST (TITLE STRING) (AUTHOR STRING)   
                 (SUBJECT STRING) (BOOK-ID FIX)>  
<SET BOOK1 <MAKE-BOOK 'TITLE "C Programming"   
                  'AUTHOR "Nuha Ali"   
                  'SUBJECT "C-Programming Tutorial"  
                  'BOOK-ID 478>>  
<SET BOOK2 <MAKE-BOOK 'TITLE "Telecom Billing"   
                  'AUTHOR "Zara Ali"   
                  'SUBJECT "C-Programming Tutorial"  
                  'BOOK-ID 501>>  
<TITLE .BOOK1>  ;  "C Programming"  
<TYPE .BOOK1>  ;  BOOK  
<1 .BOOK2>  ;  "Telecom Billing"  
<AUTHOR .BOOK2 "Paul Auster">  
<AUTHOR .BOOK2>  ;  "Paul Auster"  
<MAKE-BOOK>  ;  ("" "" "" 0)

;  "Put values into existing object"  
<DEFSTRUCT POINT VECTOR (POINT-X FIX) (POINT-Y FIX)>  
<SET MY-VECTOR [123 456 789 1011]>  
<MAKE-POINT 'POINT .MY-VECTOR 'POINT-Y 999 'POINT-X 888>  ;  [888 999 789 1011]

;  "Use field value-default and offset"  
<DEFSTRUCT RPOINT VECTOR (RPOINT-X FIX 'OFFSET 2)   
                    (RPOINT-Y FIX 456 'OFFSET 1)>  
<MAKE-RPOINT 'RPOINT-X 123>  ;  #RPOINT [456 123]  
<RPOINT-Y #RPOINT [234 567]>  ;  234

;  "Create struct without creating TYPE"  
<DEFSTRUCT PTNT (VECTOR 'NOTYPE) (PTNT-X FIX) (PTNT-Y FIX)>  
<VALID-TYPE? PTNT>  ;  #FALSE  
<PTNT-X [123 456]>  ;  123

;  "Create struct without declaration checks"  
<DEFSTRUCT PTND (VECTOR 'NODECL) (PTND-X FIX) (PTND-Y FIX)>  
<CHTYPE [FOO BAR] PTND>  ;  [FOO BAR]  
<CHTYPE [FOO BAR] POINT>  ;  ERROR

;  "Create struct with suppressed constructor"  
<DEFSTRUCT P-C (VECTOR 'CONSTRUCTOR) (P-C FIX) (P-C-Y FIX)>  
<GASSIGNED? MAKE-P-C>  ;  #FALSE  
<VALID-TYPE? P-C>  ;  P-C

;  "Create struct with INIT-ARGS"  
<DEFSTRUCT PT-TBL (TABLE ('INIT-ARGS (PURE)))   
    (PT-TBL-X FIX) (PT-TBL-Y FIX)>  
<MAKE-PT-TBL 123 456>  ; #PT-TBL %<TABLE (PURE) 123 456>

;  "Positional constructor arguments"  
<DEFSTRUCT FOO VECTOR (FOO-A ATOM) (FOO-B <OR FIX FALSE>)>  
<MAKE-FOO BAR>  ;  #FOO [BAR #FALSE ()]

;  "Custom constructor"  
<SETG NEXT-ID 0>  
<DEFSTRUCT RGBA (VECTOR 'CONSTRUCTOR  
    ('CONSTRUCTOR MAKE-RGBA   
    ('RED 'GREEN 'BLUE "OPT" ('ALPHA 255)   
    "AUX" (RGBA-ID '<SETG NEXT-ID <+ ,NEXT-ID 1>>))))  
    (RED FIX) (GREEN FIX) (BLUE FIX) (ALPHA FIX)   
    (RGBA-ID FIX)>  
<RED <MAKE-RGBA 10 20 30>>  ;  10  
<RGBA-ID <MAKE-RGBA 11 22 33>>  ;  1  
<ALPHA <MAKE-RGBA 11 22 33>>  ;  255  
<ALPHA <MAKE-RGBA 11 22 33 44>>  ;  44  
  
;  "Eval or not to eval arguments"  
<DEFSTRUCT E-PT VECTOR (E-PT-X FIX) (E-PT-Y <OR FIX FORM>)>  
<MAKE-E-PT <+ 1 2> '<+ 3 4>>  ;  #E-PT [3 <+ 3 4>]

; "Explicit default values"  
<DEFSTRUCT PT2 VECTOR (PT2-X FIX 123) (PT2-Y FIX 456)   
                  (PT2-ID FIX <ALLOCATE-ID>)>  
<SETG NEXT-ID 1>  
<DEFINE ALLOCATE-ID ("AUX" (R ,NEXT-ID))  
    <SETG NEXT-ID <+ ,NEXT-ID 1>> .R>  
<PT2-ID <MAKE-PT2>>  ;  1  
<PT2-ID <MAKE-PT2>>  ;  2  
<PT2-ID <MAKE-PT2 'PT2-ID 1001>>  ;  1001  
<PT2-ID <MAKE-PT2>>  ;  3  
<PT2-X <MAKE-PT2 'PT2-Y 0>>  ;  123  
<PT2-Y <MAKE-PT2 'PT2-Y 0>>  ;  0  
<PT2-ID <MAKE-PT2>>  ;  6
```


### DELAY-DEFINITION
```zil
;"REPLACE can be defined after DEFAULT" 
<DELAY-DEFINITION FOO-ROUTINE> 
<DEFAULT-DEFINITION FOO-ROUTINE <DEFINE FOO () 123>> 
<REPLACE-DEFINITION FOO-ROUTINE <DEFINE FOO () 456>>
<FOO>  ;  456

;"DELAY means that REPLACE is evaluated at right place" 
<DELAY-DEFINITION BAR-ROUTINE> 
<SETG BAR-RESULT 789> 
<REPLACE-DEFINITION BAR-ROUTINE 
<EVAL <FORM DEFINE BAR '() ,BAR-RESULT>>> 
<SETG BAR-RESULT 123> 
<DEFAULT-DEFINITION BAR-ROUTINE 
<EVAL <FORM DEFINE BAR '() ,BAR-RESULT>>>
<BAR>  ;  789 ("123 without DELAY")
```


### DIV
```zil
</ 20 5 2>  ;  2
```


### EMPTY?
```zil
<EMPTY? [1 2 3]>  ;  False
<EMPTY? []>  ;  True
```


### END-SEGMENT
```zil
; From The Abyss
<BEGIN-SEGMENT 0>
; Code
<END-SEGMENT>

; From Shogun
<BEGIN-SEGMENT RECORD>
; Code
<END-SEGMENT>
```


### ENDBLOCK
```zil
XYZZY!-MY-OBLIST 
<SETG FIRST!- FOO> 
<BLOCK (<GETPROP MY-OBLIST OBLIST> <ROOT>)> 
<SETG SECOND!- FOO> 
<ENDBLOCK> 
<=? ,FIRST!- ,SECOND!->  ;  #FALSE
```


### ENTRY
```zil
<REMOVE ANSWER>  ;  "Secure that ATOM not on any OBLIST"
<PACKAGE "FOO">
<SETG ANSWER 42>
<1 .OBLIST>  ;  #OBLIST (("ANSWER" ANSWER)) 
<2 .OBLIST>  ;  #OBLIST (("IFOO" IFOO))
<ENTRY ANSWER>
<1 .OBLIST>  ;  #OBLIST ()
<2 .OBLIST>  ;  #OBLIST (("IFOO" IFOO) ("ANSWER" ANSWER))
<ENDPACKAGE>
,ANSWER  ;  42 (the meaning of life)
```


### EQVB
```zil
<EQVB 250 245>  
;  00000000 00000000 00000000 11111010
;  00000000 00000000 00000000 11110101
;  -----------------------------------
;  11111111 11111111 11111111 11110000 = -16
```


### ERROR
```zil
<SET A 616>
<ERROR "MY TYPE OF ERROR." .A> 
; [error MDL0001] <stdin>:1: ERROR: "MY TYPE OF ERROR." 616
```


### EVAL
```zil
<SET F '<+ 1 2>> 
.F ; Sets up the stack operator and operands, + 1 2.
<EVAL .F> ; Evaluates the operands with the given operator from the stack to 3.
<SET A 0>
<DEFINE WRONG ('B "AUX" (A 1)) <EVAL .B>> 
<DEFINE RIGHT ("BIND" E 'B "AUX" (A 1)) <EVAL .B .E>> 
<WRONG .A> ; 1
<RIGHT .A> ; 0
```


### EVAL-IN-SEGMENT
```zil
<SET F '<+ 1 2>> 
.F  ;  <+ 1 2>
<EVAL-IN-SEGMENT "HINTS" .F (1 2 3)>  ;  3
```


### EVALTYPE
```zil
<NEWTYPE GRITCH LIST>
<EVALTYPE GRITCH>  ;  #FALSE
<EVALTYPE GRITCH LIST>  ;  "Evaluate GRITCH as a LIST"
<EVALTYPE GRITCH>  ;  LIST
#GRITCH (A <+ 1 2 3> !<SET A "BC">)
;"Make it like LISP!"  ;  (A 6 !\B !\C)
<EVALTYPE LIST FORM>  ;  "Evaluate LISTs as FORMs!"
<EVALTYPE ATOM ,LVAL>  ;  "Evaluate bare ATOM as LVAL!"
(+ 1 2)  ;  3
(SET 'A 5)
A  ;  5
```


### EXPAND
```zil
<DEFMAC INC2 (ATM "OPTIONAL" (N 1))
    <PARSE "<SET %.ATM <+ %.ATM %.N>>">>
<EXPAND '<INC2 X>>   --> <SET X <+ X 1>>
```


### FILE-FLAGS
```zil
<FILE-FLAGS CLEAN-STACK? MDL-ZIL?>

<FILE-FLAGS MDL-ZIL?>
<SETG X 123>  ;  Compiles as GLOBAL
<DEFINE MDL-ZIL-TEST () <TELL N ,X CR>>  ;  Compiles as ROUTINE
```


### FILE-LENGTH
```zil
;  "ZILF ver 0.9"
<SET CH <OPEN "READ" "../zillib/parser.zil">>
<FILE-LENGTH .CH>  ;  115629
<CLOSE .CH>
```


### FORM
```zil
<FORM + 1 2>  ;  <+ 1 2> 
<DEFINE INC-FORM (A) 
    <FORM SET .A <FORM + 1 <FORM LVAL .A>>>> 
<INC-FORM X>  ;  <SET X <+ 1 .X>>
```


### FUNCTION
```zil
<<FUNCTION (X1 X2) <+ .X1 .X2>> 5 4>  ;  9

<SETG SQUARE <FUNCTION (X) <* .X .X>>>
<SQUARE 5>  ;  25

<SETG POWER-TO <FUNCTION ACT (X "OPT" (Y 2))
    <COND (<=? .Y 0> <RETURN 1 .ACT>)>
    <REPEAT ((Z 1) (I 0))
        <SET Z <* .Z .X>>
        <SET I <+ .I 1>>
        <COND (<=? .I .Y> <RETURN .Z>)>>>>
<POWER-TO 2 3>  ;  8
<POWER-TO 3 0>  ;  1
```


### G=?
```zil
<G=? 5 4>  ;  T
<G=? 5 5>  ;  T
```


### GASSIGNED?
```zil
<GASSIGNED? X>  ;  False 
<SETG X 1> 
<GASSIGNED? X>  ;  True
```


### GBOUND?
```zil
<SETG X 42> 
<GASSIGNED? X>  ;  True 
<GBOUND? X>  ;  True 
<GUNASSIGN X>
<GASSIGNED? X>  ;  False 
<GBOUND? X>  ;  True
```


### GC
```zil
<GC>  ;  T
<GC 0 T 5>  ;  T
```


### GDECL
```zil
<GDECL (X) FIX>
<GDECL (X) <OR FIX STRING>>
<GDECL (X) <LIST FIX ANY FIX>>       ;  At least 3 elements
<GDECL (X) !<LIST FIX ANY FIX>>      ;  Exactly 3 elements
<GDECL (X) <LIST [3 FIX]>>
<GDECL (X) <LIST [OPT FIX] [REST FIX]>>
```


### GET-DECL
```zil
<GET-DECL BOOLEAN>  ;  #FALSE
<PUT-DECL BOOLEAN '<OR ATOM FALSE>>
<GET-DECL BOOLEAN>  ;  <OR ATOM FALSE>
```


### GETB
```zil
<GETB <TABLE (BYTE) !\A !\B !\C !\D> 2>  ;  !\C
```


### GETPROP
```zil
<PUTPROP FOO BAR BAZ> 
<GETPROP FOO BAR>  ;  BAZ  
<GETPROP FOO BAZ>  ;  #FALSE 
<GETPROP FOO BAZ "Value not found.">  ;  "Value not found." 
<SET L (1 2 3)>
<PUTPROP .L FOO 456>
.L  ;  (1 2 3)
<GETPROP .L FOO>  ;  456
```


### GLOBAL
```zil
<GLOBAL MYVAR 0>
```


### GROW
```zil
<SET V1 [1 2 3]>
<SET V2 <GROW .V1 1 1>>
<LVAL V1>  ;  [1 2 3 #FALSE ()]
<LVAL V2>  ;  [#FALSE () 1 2 3 #FALSE ()]
<2 .V1 4>
<LVAL V1>  ;  [1 4 3 #FALSE ()]
<LVAL V2>  ;  [#FALSE () 1 4 3 #FALSE ()]
<TOP .V1>  ;  [#FALSE () 1 4 3 #FALSE ()]
```


### GUNASSIGN
```zil
<SETG X 1>
<GASSIGNED? X>  ;  True
<GUNASSIGN X>
<GASSIGNED? X>  ;  False
```


### GVAL
```zil
<SETG X 5>
<GVAL X>  ;  5 
,X  ;  5
```


### IFFLAG
```zil
<COMPILATION-FLAG MYFLAG <>>
<IFFLAG (MYFLAG <SETG FOO "NOT OFF">) (T <SETG FOO "OFF">)>
,FOO  ;  "OFF"
```


### ILIST
```zil
<ILIST 4 2>  ;  (2 2 2 2)
<SET A 0>
<ILIST 4 '<SET A <+ .A 1>>>  ;  (1 2 3 4)
```


### IMAGE
```zil
<DEFINE FOO () 
    <IMAGE 70> 
    <IMAGE 79> 
    <IMAGE 79> 
    <CRLF>>
<FOO>  ;  "FOO"
```


### INCLUDE
```zil
;"Searches for file "foofoo.zil" which contains the definition for  <DEFINITIONS "FOOFOO"> ..."
<INCLUDE "FOOFOO">
```


### INCLUDE-WHEN
```zil
<DEFINITIONS "FOO">
<SETG AAAA 1234>
<END-DEFINITIONS>
<GASSIGNED? AAAA>  ;  #FALSE
<REMOVE AAAA>  ;  "Secure that ATOM not on any OBLIST"
<INCLUDE-WHEN <=? 1 2> "FOO">
<GASSIGNED? AAAA>  ;  #FALSE
<REMOVE AAAA>  ;  "Secure that ATOM not on any OBLIST"
<INCLUDE-WHEN <=? 1 1> "FOO">
,AAAA  ;  1234
```


### INDENT-TO
```zil
<DEFINE PRINT-2-COL (LST) 
    <REPEAT ((I 0)) 
        <SET I <+ .I 1>> 
        <COND (<G? .I <LENGTH .LST>> <RETURN>)> 
        <COND (<1? <MOD .I 2>> 
                            <INDENT-TO 3>  
                            <PRINC <.I .LST>>) 
                       (T  <INDENT-TO 15>  
                           <PRINC <.I .LST>>  
                           <CRLF>)>> 
    <CRLF>> 
<PRINT-2-COL ("Apple" "Banana" "Orange" "Lime")> 
;  Apple       Banana 
;  Orange  Lime
```


### INDEX
```zil
<SETG OFF3 <OFFSET 3 '<VECTOR> 'STRING>>
<INDEX ,OFF3>  ;  3
```


### INDICATOR
```zil
<DEFINE LAST-ASOC ()
    <REPEAT ((A <ASSOCIATIONS>))
        <COND (<=? .A <>> <RETURN <>>)
        (<=? <NEXT .A> <>> <RETURN .A>)>
   <SET A <NEXT .A>>>>
<PUTPROP NEW-ASOC TEXT "Hello, world!">
<SET A <LAST-ASOC>>
<INDICATOR .A>  ;  TEXT
```


### INSERT
```zil
<INSERT "FOO-1" <MOBLIST OB>>  ;  FOO-1!-OB
<INSERT <ATOM "FOO-2"> <MOBLIST OB>>  ;  FOO-2!-OB
<INSERT <REMOVE "FOO-2" <MOBLIST OB>> <MOBLIST OB2>>  ;  FOO-2!-OB2
<INSERT FOO-3 <MOBLIST OB>>  ;  Error (Interpreter already placed it on <1 .OBLIST>

;  "Returns FOO from OB. Creates ATOM/OBLIST if needed."
<OR <LOOKUP "FOO" <MOBLIST OB>> <INSERT "FOO" <MOBLIST OB>>  ;  FOO!-OB
FOO!-OB  ;  FOO!-OB
BAR!-OB  ;  BAR!-OB
<MOBLIST OB>  ;  #OBLIST (("FOO" FOO!-OB) ("BAR" BAR!-OB))
```


### INSERT-FILE
```zil
<INSERT-FILE "rooms">  ;  Include "rooms.zil" from current directory 
<INSERT-FILE "zillib/parser">  ;  Include "parser.zil" from subdir "zilllib"
```


### ISTRING
```zil
<ISTRING 4 !\A>  ;  "AAAA"
<SET A 64>
<ISTRING 4 '<ASCII <SET A <+ .A 1>>>>  ;  "ABCD"
```


### ITABLE
```zil
<ITABLE 3>  ;  [0 0 0 0 0 0] (3x#WORD)
<ITABLE 3 1>  ;  [0 1 0 1 0 1] (3x#WORD)
<ITABLE WORD 3 1>  ;  [0 3 0 1 0 1 0 1] (#WORD + 3x#WORD)
<ITABLE 3 (BYTE) 1>  ;  [1 1 1] (3x#BYTE)
<ITABLE 3 (LENGTH BYTE) 1>  ;  [3 1 1 1] (#BYTE + 3x#BYTE)
<ITABLE BYTE 3 1>  ;  [3 0 1 0 1 0 1] (#BYTE + 3x#WORD)
<ITABLE 3 (LEXV) 1 2 3>  ;  [0 1 2 3 0 1 2 3 0 1 2 3] (3x(#WORD #BYTE #BYTE))
<ITABLE 3 (LENGTH LEXV) 1 2 3>  ;  [0 9 0 1 2 3 0 1 2 3 0 1 2 3] (#WORD + 3x(#WORD #BYTE #BYTE))
```


### ITEM
```zil
<DEFINE LAST-ASOC ()
    <REPEAT ((A <ASSOCIATIONS>))
        <COND (<=? .A <>> <RETURN <>>)
        (<=? <NEXT .A> <>> <RETURN .A>)>
    <SET A <NEXT .A>>>>
<PUTPROP NEW-ASOC TEXT "Hello, world!">
<SET A <LAST-ASOC>>
<ITEM .A>  ;  NEW-ASOC
```


### IVECTOR
```zil
<IVECTOR 4 2>  ;  [2 2 2 2]
<SET A 0>
<IVECTOR 4 '<SET A <+ .A 1>>>  ;  [1 2 3 4]
```


### L=?
```zil
<L=? 5 4>  ;  <>
<L=? 5 5>  ;  T
```


### LEGAL?
```zil
;  "Activation"
<DEFINE FOO ACT () <SETG ACT .ACT> <LEGAL? .ACT>>
<FOO>  ;  T, "ACT legal inside function"
<LEGAL? ,ACT>  ;  #FALSE, "ACT illegal outside function"

;  "Environment"
<DEFINE BAR () <BAZ>>
<DEFINE BAZ ("BIND" ENV) <SETG ENV .ENV> <LEGAL? .ENV>>
<BAR>  ;  T, "Sets ENV to BARs environment"
<LEGAL? ,ENV>  ;  #FALSE, "BARs environment illegal"
<BAZ>  ;  T, "Sets ENV to ROOT environment" 
<LEGAL? ,ENV>  ;  T, "ROOTs environment always legal"
```


### LENGTH
```zil
<LENGTH <LIST 1 2 3>>  ;  3
```


### LENGTH?
```zil
<LENGTH? (1 2 3) 1>  ;  False
<LENGTH? (1 2 3) 3>  ;  3
<NOT <NOT <LENGTH? (1 2 3) 4>>>  ;  True
```


### LINK
```zil
<LINK '<INSERT-FILE "HEDGEMAZE"> "H" <ROOT>>
```


### LIST
```zil
<LIST 1 2 "AB" !\C>  ;  (1 2 "AB" !\C)
(1 2 "AB" !\C)  ;  (1 2 "AB" !\C)
```


### LONG-WORDS?
```zil
;  For example, the table might be defined as equivalent to the following.

<CONSTANT LONG-WORDS-TABLE
    <TABLE 2
        ,W?HEMIDEMIS "hemidemisemiquaver"
        ,W?SUPERCALI "supercalifragilisticexpialidocious">>

;  For another example.
<VERSION 5>
<LONG-WORDS? T>
<OBJECT FOO (SYNONYM HEMIDEMISEMI)>
<VOC "SUPERCALIFRAG">
<ROUTINE GO ()
    <TELL "Table length = " N <GET ,LONG-WORDS-TABLE 0> CR>
    <TELL "W?SUPERCALIFRAG = " N ,W?SUPERCALIFRAG CR>
    <TELL "WORD 1 = " N <GET ,LONG-WORDS-TABLE 1> CR>
    <TELL "WORD 2 = " <GET ,LONG-WORDS-TABLE 2> CR>
    <TELL "W?HEMIDEMISEMI = " N ,W?HEMIDEMISEMI CR>
    <TELL "WORD 3 = " N <GET ,LONG-WORDS-TABLE 3> CR>
    <TELL "WORD 4 = " <GET ,LONG-WORDS-TABLE 4> CR>
>
```


### LOOKUP
```zil
<LOOKUP "FIX" <ROOT>>  ;  FIX
FOO!-MYOBLIST
<LOOKUP "FOO" <ROOT>>  ;  #FALSE
<LOOKUP "FOO" <MOBLIST MYOBLIST>>  ;  FOO!-MYOBLIST
```


### LPARSE
```zil
<LPARSE "1 FOO [3]">  ;  (1 FOO [3])
<LPARSE " ">  ;  ()
<SET A 0>
<DEFINE NXT () <SET A <+ .A 1>>>
<LPARSE "%<NXT> %<NXT> %<NXT>">  ;  (1 2 3)
```


### LSH
```zil
<LSH 4 1>  ;  8 
<LSH 4 -2>  ;  1
```


### LVAL
```zil
<SET X 5> 
<LVAL X>  ;  5
.X  ;  5
```


### M-HPOS
```zil
<PRINC "Hello"><M-HPOS .OUTCHAN>  ;  Hello5
```


### MAKE-GVAL
```zil
<SET FOO BAR>
<SETG BAR 123>
<MAKE-GVAL .FOO>  ;  ,BAR
<EVAL <MAKE-GVAL .FOO>>  ;  123
```


### MAPF
```zil
<MAPF ,VECTOR ,+ (1 2 3) [10 11 12]>  ;  [11 13 15]
<MAPF ,STRING 1
    ["Zil" "is" "lots of" "fun"]>  ;  "Zilf"
<MAPF ,VECTOR
    <FUNCTION (N) <* .N .N>> (1 2 3)>  ;  [1 4 9]
<DEFINE SETG-MANY ("TUPLE" TUP)
    <MAPF <>
    ,SETG
    .TUP
    <REST .TUP </ <LENGTH .TUP> 2>>>>
<SETG-MANY VAR-1 VAR-2 VAR-3 100 55 616>
,VAR-1  ;  100
,VAR-2  ;  55
,VAR-3  ;  616
<DEFINE LNUM (N)
  <MAPF ,LIST
    <FUNCTION ()
      <COND (<=? 0 <SET N <- .N 1>>> <MAPSTOP .N>)
                     (ELSE .N)>>>>
<LNUM 5>  ;  (4 3 2 1 0)
```


### MAPLEAVE
```zil
;  "Return first non-zero value in STRUC" 
<DEFINE FIRST-N0 (STRUC) 
  <MAPF <> <FUNCTION (X) 
    <COND (<N==? .X 0> <MAPLEAVE .X>)>> .STRUC>> 
<FIRST-N0 [0 0 0 "ZIL" 6 0]>  ;  "ZIL"
```


### MAPR
```zil
<SET FOO [1 2 3]> 
;  "Triple value of struct" 
<MAPR <> <FUNCTION (L) <1 .L <* <1 .L> 3>>> .FOO> 
.FOO  ;  [3 6 9]
```


### MAPRET
```zil
<SET FOO (65 66 67 68)>
<MAPF ,LIST
    #FUNCTION ((L)
    <MAPRET <ASCII .L>>) .FOO>  ;  (!\A !\B !\C !\D)
```


### MAPSTOP
```zil
<DEFINE FIRST-THREE (STRUC "AUX" (I 3))
    <MAPF ,LIST
    <FUNCTION (E)
        <COND (<0? <SET I <- .I 1>>> <MAPSTOP .E>)>
    .E> .STRUC>>
<FIRST-THREE "ABCDEFG">  ;  (!\A !\B !\C)
```


### MAX
```zil
<MAX 2 3 4 1>  ;  4
```


### MEMBER
```zil
<MEMBER "BC" "ABCD">  ;  "BCD"
<MEMBER 2 (1 2 3 4)>  ;  (2 3 4)
<MEMBER 0 (1 2 3 4)>  ;  #FALSE <>
```


### MEMQ
```zil
<MEMQ "BC" "ABCD">  ;  #FALSE <>
<MEMQ 2 (1 2 3 4)>  ;  (2 3 4)
<MEMQ 0 (1 2 3 4)>  ;  #FALSE <>
```


### MIN
```zil
<MIN 2 3 4 1>  ;  1
```


### MOBLIST
```zil
<INSERT "FOO" <MOBLIST NEW-OBLIST>>  ;  FOO!-NEW-OBLIST
FOO!-NEW-OBLIST  ;  "This can also be done with trailer"
```


### MOD
```zil
<MOD 15 4>  ;  3
<MOD -15 4>  ;  -3
<MOD -15 -4>  ;  -3
<MOD 15 -4>  ;  3
```


### MSETG
```zil
<MSETG MSG-CANT-DO-THAT "You can't do that!">
...
<TELL ,MSG-CANT-DO-THAT CR>
```


### N==?
```zil
<SET X 1>
<N==? .X 1>  ;  False
<SET X (1 2 3)>
<N==? .X (1 2 3)>  ;  True
```


### N=?
```zil
<N=? 1 1>  ;  FALSE
<N=? 1 2>  ;  TRUE
```


### NEWTYPE
```zil
<NEWTYPE GARGLE CHARACTER>
<TYPEPRIM GARGLE>  ;  FIX
<SET A <CHTYPE 65 GARGLE>>
<TYPE .A>  ;  GARGLE
<PRIMTYPE .A>  ;  FIX

<NEWTYPE FIRSTNAME ATOM>
<NEWTYPE LASTNAME FIRSTNAME>
<=? ALFONSO #FIRSTNAME ALFONSO>  ;  #FALSE
<=? #FIRSTNAME MADISON #LASTNAME MADISON>  ;  #FALSE
<=? #LASTNAME MADISON #LASTNAME MADISON>  ;  T
<NEWTYPE 2FIXLIST LIST '!<LIST FIX FIX>>
#2FIXLIST (1 2)  ;  Ok
#2FIXLIST (1 2 3)  ;  Error
```


### NEXT
```zil
<DEFINE FIND-ASOC (ITEM)
  <REPEAT ((A <ASSOCIATIONS>))
    <COND (<=? .A <>> <RETURN <>>)>
    <COND (<==? .ITEM <ITEM .A>> <RETURN .A>)>
  <SET A <NEXT .A>>>>
<PUTPROP NEW-ASOC TEXT "Hello, world!">
<FIND-ASOC NEW-ASOC>  ;  #ASOC (NEW-ASOC TEXT "Hello, world!")
```


### NOT
```zil
<NOT <>>  ;  T
<NOT T>  ;  #FALSE <>
<NOT <=? 1 2>>  ;  T (Same as <N=? 1 2>
```


### NTH
```zil
<NTH <VECTOR "AB" "CD" "EF"> 2>  ;  "CD"
<2 <VECTOR "AB" "CD" "EF">>  ;  "CD"
```


### OBJECT
```zil
<OBJECT LAMP
  (IN LIVING-ROOM)
  (SYNONYM LAMP LANTERN LIGHT)
  (ADJECTIVE BRASS)
  (DESC "brass lantern")
  (FLAGS TAKEBIT LIGHTBIT)
  (ACTION LANTERN)
  (FDESC "A battery-powered brass lantern is on the trophy case.")
  (LDESC "There is a brass lantern (battery-powered) here.")
  (SIZE 15)>
```


### OBLIST?
```zil
<==? <OBLIST? STRING> <ROOT>>  ;  T   
<OBLIST? <ATOM "SPANK-NEW-ATOM">>  ;  #FALSE
<==? <OBLIST? FOO!-MY-OBLST> <MOBLIST MY-OBLST>>  ;  T
```


### OFFSET
```zil
<SETG OFF1 <OFFSET 1 '<VECTOR FIX>>>
<SETG OFF2 <OFFSET 2 '<VECTOR FIX CHARACTER>>>
<SETG OFF3 <OFFSET 3 '<VECTOR> 'STRING>>
<GET-DECL ,OFF2>  ;  <VECTOR FIX CHARACTER>
<SET V [1 !\A "BCD"]>
<OFF1 .V>  ;  1
<OFF3 .V>  ;  "BCD"
<OFF2 .V !\B>  ;  [1 !\B "BCD"]
<OFF1 .V !\A>  ;  ERROR
<2 .V 65>
<OFF2 .V>  ;  ERROR
```


### OPEN
```zil
;  "ZILF ver 0.9"
 <SET CH <OPEN "READ" "../zillib/parser.zil">>
 <SET BUFFER <ISTRING 1000>>
 <READSTRING .BUFFER .CH ";">  ;  124 ;"READ until first ;"
 <CLOSE .CH>
```


### OR
```zil
<OR <=? 1 2> <=? 1 1>>  ;  True 
 <OR <=? 1 1> <SET X 2>> ;  X is never set to 2 because first predicate evaluates to true 
 <SET X <OR 0 1 2 3>>  ;  X is set to 0 
 <SET X <OR <> 1 2 3>>  ;  X is set to 1
```


### OR?
```zil
<OR? <=? 1 2> <=? 1 1>>  ;  True
<OR? <=? 1 1> <SET X 2>>  ;  X is set to 2 because all expressions are evaluated
```


### ORB
```zil
<ORB 33 96>  ;  97
<ORB 33 96 64>  ;  97
```


### PACKAGE
```zil
;  "Define PACKAGE"
<REMOVE ANSWER>  ;  "Secure that ATOM not on any OBLIST"
<REMOVE DBL-ANSWER>
<REMOVE ROOT-ANSWER>
<REMOVE SECRET>
<PACKAGE "FOO">
<ENTRY ANSWER>
<SETG ANSWER 42>
<SETG SECRET 12345>
<RENTRY ROOT-ANSWER>
<SETG ROOT-ANSWER 21>
<ENDPACKAGE>
<TYPE? <GETPROP FOO!-PACKAGE OBLIST> OBLIST>  ;  OBLIST
<TYPE? <GETPROP IFOO!-FOO!-PACKAGE OBLIST> OBLIST>  ;  OBLIST
<GASSIGNED? ANSWER>  ;  #FALSE
<GASSIGNED? ANSWER!-FOO!-PACKAGE>  ;  T
<GASSIGNED? SECRET!-IFOO!-FOO!-PACKAGE>  ;  T
,ANSWER!-FOO!-PACKAGE  ;  42
,SECRET!-IFOO!-FOO!-PACKAGE  ;  12345
,ROOT-ANSWER  ;  21

;  "PACKAGEs can be defined additive"
<PACKAGE "FOO">
<SETG DBL-ANSWER <* ,ANSWER 2>>
<ENTRY DBL-ANSWER>
<ENDPACKAGE>
,ANSWER!-FOO!-PACKAGE  ;  42
,DBL-ANSWER!-FOO!-PACKAGE  ;  84

;  "USE adds external OBLIST to local OBLIST-path"
<REMOVE ANSWER>  ;  "Secure that ATOM not on any OBLIST"
<LENGTH .OBLIST>  ;  2
<USE "FOO">
<LENGTH .OBLIST>  ;  3
,ANSWER  ;  42
<GASSIGNED? SECRET>  ;  #FALSE
,SECRET!-IFOO  ;  12345
```


### PARSE
```zil
<PARSE "FOO">  ;  FOO
<PARSE "+">  ;  + 
<PARSE "+" 10 <GETPROP PACKAGE OBLIST>>  ;  +!-PACKAGE
<PARSE "23">  ;  23
<PARSE "(1 2 3)">  ;  (1 2 3)
<PARSE "<+ 12 34>">  ;  <+ 12 34>
<PARSE "%<+ 12 34>">  ;  46
<PARSE "<+ .A .B>" 10 <MOBLIST OB>>  ;  <+!-OB <LVAL!-OB A!-OB> <LVAL!-OB B!-OB>>
<PARSE " ">  ;  ERROR (No expression)
<PARSE "1 2 3">  ;  1 (Only 1st expression)
```


### PNAME
```zil
<PNAME FOO> ; "FOO"
<PNAME FOO!-NEW-OBLIST> ; "FOO"
<UNPARSE FOO!-NEW-OBLIST> ; "FOO!-NEW-OBLIST"
```


### PRIMTYPE
```zil
<PRIMTYPE !\A>  ;  FIX
<PRIMTYPE <+1 2>>  ;  FIX
<PRIMTYPE "ABC">  ;  STRING
```


### PRIN1
```zil
<PRIN1 !\A>  ;  !\A
<PRIN1 42>  ; 42
<PRIN1 "Hello, world!">  ;  "Hello, world!"
<PRIN1 (1 2 3)>  ;  (1 2 3)
<PRIN1 <+ 1 2>>  ;  3
```


### PRINC
```zil
<PRINC !\A>  ;  A
<PRINC 42>  ;  42
<PRINC "Hello, world!">  ;  Hello, world!
<PRINC (1 2 3)>  ;  (1 2 3)
<PRINC <+ 1 2>>  ;  3
```


### PRINT
```zil
<PRINT !\A>  ;  !\A<space>
<PRINT 42>  ; 42<space>
<PRINT "Hello, world!">  ;  "Hello, world!"<space>
<PRINT (1 2 3)>  ;  (1 2 3)<space>
<PRINT <+ 1 2>>  ;  3<space>
```


### PRINT-MANY
```zil
<PRINT-MANY .OUTCHAN PRINC "Hello" !\! PRMANY-CRLF>  ;  Hello!\n
<PRINT-MANY .OUTCHAN PRIN1 "string" !\c PRMANY-CRLF>  ;  "string"!\c\n
```


### PRINTTYPE
```zil
<DEFINE ROMAN-PRINT (ROMAN "AUX" (RNUM <CHTYPE .ROMAN FIX>))
<COND (<OR <L=? .RNUM 0> <G? .RNUM 3999>>
     <PRINC <CHTYPE .NUMB TIME>>)
    (T
        <RCPRINT </ .RNUM 1000> '![!\M]>
        <RCPRINT </ .RNUM 100>  '![!\C !\D !\M]>
        <RCPRINT </ .RNUM 10>   '![!\X !\L !\C]>
        <RCPRINT    .RNUM       '![!\I !\V !\X]>)>>
<DEFINE RCPRINT (MODN V)
<SET MODN <MOD .MODN 10>>
<COND (<==? 0 .MODN>)
        (<==? 1 .MODN> <PRINC <1 .V>>)
        (<==? 2 .MODN> <PRINC <1 .V>> <PRINC <1 .V>>)
        (<==? 3 .MODN> <PRINC <1 .V>> <PRINC <1 .V>>
                                                                      <PRINC <1 .V>>)
        (<==? 4 .MODN> <PRINC <1 .V>> <PRINC <2 .V>>)
        (<==? 5 .MODN> <PRINC <2 .V>>)
        (<==? 6 .MODN> <PRINC <2 .V>> <PRINC <1 .V>>)
        (<==? 7 .MODN> <PRINC <2 .V>> <PRINC <1 .V>>
                                                                      <PRINC <1 .V>>)
        (<==? 8 .MODN> <PRINC <2 .V>> <PRINC <1 .V>>
                                       <PRINC <1 .V>> <PRINC <1 .V>>) 
        (<==? 9 .MODN> <PRINC <1 .V>> <PRINC <3 .V>>)>> 
<NEWTYPE ROMAN FIX>
<PRINTTYPE ROMAN ,ROMAN-PRINT>
<==? <PRINTTYPE ROMAN> ,ROMAN-PRINT>
 #ROMAN 1984  ;  MCMLXXXIV

<NEWTYPE ROMAN2 FIX>
<PRINTTYPE ROMAN2 ROMAN>  ;  "Copies active handler, if exists"
#ROMAN2 2020  ;  MMXX

<PRINTTYPE ROMAN FIX>
<=? <PRINTTYPE ROMAN> <>>  ;  T
#ROMAN 2020  ;  2020
;  "Change in ROMAN doesn’t affect ROMAN2"

#ROMAN2 2020  ;  MMXX
<PRINTTYPE FIX ,ROMAN-PRINT>  ;  "Works on built-in too!"
23  ;  XXIII
<PRINTTYPE FORM <FUNCTION (F) <PRIN1 <CHTYPE .F LIST>>>>
<FORM + 1 2>  ;  (+ I II)
```


### PROG
```zil
<PROG ((X 1)) #DECL ((X) FIX)  
    <PROG ((X 2)) <PRIN1 .X>> <PRIN1 .X>>  ;  "21" 
<DEFINE TEST-PROG-AS-REPEAT ()
    <PRINC "START ">
    <PROG ((X 0))
        <SET X <+ .X 1>>
        <PRIN1 .X>
        <COND (<=? .X 3> <RETURN>)>  ;  "--> exit block"
        <AGAIN>  ;  "--> repeat"
    >
    <PRINC " END">
>
    <TEST-PROG-AS-REPEAT>  ;  "START 123 END"
```


### PROPDEF
```zil
;  "Ordinary property"
<PROPDEF HEIGHT 72>
<OBJECT OBJ1>
<OBJECT OBJ2 (HEIGHT 80)>

;  "Implies, inside routine"
<GETP ,OBJ1 ,P?HEIGHT>  ;  72
<GETP ,OBJ2 ,P?HEIGHT>  ;  80

;  "Basic pattern"
<PROPDEF HEIGHT <>
    (HEIGHT FEET:FIX FOOT INCHES:FIX = 2 <WORD .FEET>
        <BYTE .INCHES>)
    (HEIGHT FEET:FIX FT INCHES:FIX = 2 <WORD .FEET>
        <BYTE .INCHES>)>
<OBJECT GIANT (HEIGHT 10 FT 8)>

;  "Implies, inside routine"
<=? <GET <GETPT ,GIANT ,P?HEIGHT> 0> 10>
<=? <GETB <GETPT ,GIANT ,P?HEIGHT> 2> 8>

;  "Basic pattern with OPT"
<PROPDEF HEIGHT <> (HEIGHT FEET:FIX FT "OPT" INCHES:FIX =
    <WORD .FEET> <BYTE .INCHES>)>
<OBJECT GIANT1 (HEIGHT 100 FT)>
<OBJECT GIANT2 (HEIGHT 50 FT 11)>

;  "Implies, inside routine"
<=? <PTSIZE <GETPT ,GIANT1 ,P?HEIGHT>> 3>
<=? <GET <GETPT ,GIANT1 ,P?HEIGHT> 0> 100>
<=? <GETB <GETPT ,GIANT1 ,P?HEIGHT> 2> 0>
<=? <PTSIZE <GETPT ,GIANT2 ,P?HEIGHT>> 3>
<=? <GET <GETPT ,GIANT2 ,P?HEIGHT> 0> 50>
<=? <GETB <GETPT ,GIANT2 ,P?HEIGHT> 2> 11>

;"Basic pattern with MANY"
<PROPDEF TRANSLATE <> (TRANSLATE "MANY" A:ATOM N:FIX =
    "MANY" <VOC .A BUZZ> <WORD .N>)>
<OBJECT NUMBERS (TRANSLATE ONE 1 TWO 2)>

;"Implies, inside routine"
<=? <PTSIZE <GETPT ,NUMBERS ,P?TRANSLATE>> 8>
<=? <GET <GETPT ,NUMBERS ,P?TRANSLATE> 0> ,W?ONE>
<=? <GET <GETPT ,NUMBERS ,P?TRANSLATE> 1> 1>
<=? <GET <GETPT ,NUMBERS ,P?TRANSLATE> 2> ,W?TWO>
<=? <GET <GETPT ,NUMBERS ,P?TRANSLATE> 3> 2>

;  "Pattern with constants"
<PROPDEF HEIGHT <> (HEIGHT FEET:FIX FT INCHES:FIX =
    (HEIGHTSIZE 3) (H-FEET <WORD .FEET>)
    (H-INCHES <BYTE .INCHES>))>
<=? ,HEIGHTSIZE 3>
<=? ,H-FEET 0>
<=? ,H-INCHES 2>

;  "DIR sets pattern for all DIRECTIONS"
<PROPDEF DIRECTIONS <> (DIR GOES TO R:ROOM =
    (MY-UEXIT 3) <WORD 0> (MY-REXIT <ROOM .R>))>
<DIRECTIONS NORTH SOUTH>
<OBJECT HOUSE (SOUTH GOES TO WOODS)>
<OBJECT WOODS (NORTH GOES TO HOUSE)>

;  "Implies, inside routine"
<=? <PTSIZE <GETPT ,HOUSE ,P?SOUTH>> ,MY-UEXIT>
<=? <GETB <GETPT ,HOUSE ,P?SOUTH> ,MY-REXIT> ,WOODS>

;  "DIR sets implicit DIRECTIONS"
<PROPDEF DIRECTIONS <> (DIR GOES TO R:ROOM =
    (MY-UEXIT 3) <WORD 0> (MY-REXIT <ROOM .R>))>
<DIRECTIONS NORTH SOUTH>
<OBJECT HOUSE (EAST GOES TO WOODS)>
<OBJECT WOODS (WEST GOES TO HOUSE)>

;  "Implies, inside routine"
<=? <PTSIZE <GETPT ,HOUSE ,P?EAST>> ,MY-UEXIT>
<=? <GETB <GETPT ,HOUSE ,P?EAST> ,MY-REXIT> ,WOODS>
<BAND <GETB ,W?EAST 4> ,PS?DIRECTION>

;  "VOC in pattern adds word to vocabulary"
<PROPDEF FOO <> (FOO A:ATOM = <VOC .A PREP>)>
<OBJECT BAR (FOO FOO)>

;  "Implies, inside routine"
<=? <GETP ,BAR ,P?FOO> ,W?FOO>

;  "Complex PROPDEF (DIRECTIONS from Zork Zero)"
<PROPDEF DIRECTIONS <>
    (DIR TO R:ROOM = (UEXIT 1) (REXIT <ROOM .R>))
    (DIR S:STRING = (NEXIT 2) (NEXITSTR <STRING .S>))
    (DIR SORRY S:STRING = (NEXIT 2) (NEXITSTR <STRING .S>))
    (DIR PER F:FCN = (FEXIT 3)
        (FEXITFCN <WORD .F>) <BYTE 0>)
    (DIR TO R:ROOM IF F:GLOBAL "OPT" ELSE S:STRING =
        (CEXIT 4) (REXIT <ROOM .R>) (CEXITFLAG <GLOBAL .F>)
        (CEXITSTR <STRING .S>))
    (DIR TO R:ROOM IF O:OBJECT IS OPEN "OPT" ELSE S:STRING =
        (DEXIT 5) (DEXITOBJ <OBJECT .O>)
        (DEXITSTR <STRING .S>) (DEXITRM <ROOM .R>))>
```


### PTABLE
```zil
<PTABLE 1 2 3 4>
```


### PUT
```zil
<PUT ,MYTABLE 1 123>  ;  Stores 123 at position 1 in MYTABLE
<PUT 0 8 <BOR <GET 0 8> 2>>  ;  Sets bit 1 in Flags 2 in header (force monospace)
```


### PUT-DECL
```zil
<DECL? T BOOLEAN>  ;  Error 
<PUT-DECL BOOLEAN '<OR ATOM FALSE>>
<DECL? T BOOLEAN>  ;  T
<DECL? "Hi" BOOLEAN>  ;  #FALSE
```


### PUTB
```zil
<PUTB ,MYTABLE 1 !\A>  ;  Stores character A at position 1 in MYTABLE
```


### PUTPROP
```zil
<SET L (1 2 3)>
<PUTPROP .L FOO "Hello">  ;  (1 2 3)
<GETPROP .L FOO>  ;  "Hello"
<PUTPROP .L FOO>  ;  "Hello"
<GETPROP .L FOO>  ;  #FALSE

;  "PROPSPEC, loop through all words and add to buzz"
<VERSION XZIP>
<OBJECT FOO
    (ADJECTIVE SMALL CURIOUS)
    (MYBUZZ "ABCD" "BAR" "BAZ")>
<DEFINE MYBUZZ-PROP (L)
    <SET L <REST .L>>  ;  "Ignore MYBUZZ in LIST"
    <MAPF ,LIST <FUNCTION (W) <VOC .W BUZZ>> .L>>
<PUTPROP MYBUZZ PROPSPEC MYBUZZ-PROP>
<ROUTINE GO () <TEST-PROPSPEC>>
<ROUTINE TEST-PROPSPEC ("AUX" W)
    <TELL "Part-of-Speech, 4 = BUZZ" CR>
    <SET W W?ABCD>
    <TELL "ABCD = " N <GETB .W 6> CR>
    <SET W W?BAR>
    <TELL "BAR = " N <GETB .W 6> CR>
    <SET W W?BAZ>
    <TELL "BAZ = " N <GETB .W 6> CR>>
```


### PUTREST
```zil
<PUTREST (1 2 3) (A B)>  ;  (1 A B)

<SET L1 [<SET L2 (1 2 3)>]>
<PUTREST .L2 (A B)>
.L1 ;  [(1 A B)]

<SET L1 [1 2 3]>
<SET L2 <PUTREST (!.L1) (A B)>>
.L1  ;  [1 2 3]
.L2  ;  (1 A B)

<SET L1 (1 2 3 4 5 6 7 8 9)>
<PUTREST <REST .L1 3> <REST .L1 7>>
.L1  ;  (1 2 3 4 8 9)
```


### QUIT
```zil
<QUIT>
```


### QUOTE
```zil
<SET F <QUOTE <+ 1 2>> ; Or <SET F '<+ 1 2>>
.F  ;  <+ 1 2>
<EVAL .F>  ;  3
'%<+ 1 2>  ;  3
```


### READSTRING
```zil
;"ZILF ver 0.9"
<SET CH <OPEN "READ" "../zillib/parser.zil">> 
<SET BUFFER <ISTRING 10>>
<READSTRING .BUFFER .CH>  ;  10
<LVAL BUFFER>  ;  "\"Library h"
<READSTRING .BUFFER .CH 6>  ;  6
<LVAL BUFFER>  ;  "eader\"ry h"
<READSTRING .BUFFER .CH "ZIL">  ;  10
<LVAL BUFFER>  ;  "\n\n<SETG "
<CLOSE .CH>  ;  "\n = CR+LF"
```


### REMOVE
```zil
<OBJECT ANIMAL>
<OBJECT CAT (LOC ANIMAL)>
<REMOVE ,CAT>  ;  Detach CAT from ANIMAL
```


### RENTRY
```zil
<REMOVE ANSWER>  ;  "Secure that ATOM not on any OBLIST"
<PACKAGE "FOO"> 
<SETG ANSWER 42> 
<RENTRY ANSWER> 
<ENDPACKAGE> 
,ANSWER  ;  42 ;”Accessible without previous USE”
```


### REPEAT
```zil
<REPEAT ((X 1)) #DECL ((X) FIX)  
    <REPEAT ((X 2)) <PRIN1 .X> <RETURN>>  
    <PRIN1 .X> <RETURN>>  ;  "21"
<DEFINE TEST-REPEAT () 
    <PRINC "START "> 
    <REPEAT ((X 0)) 
        <SET X <+ .X 1>> 
        <PRIN1 .X> 
        <COND (<=? .X 3> <RETURN>)>  ;  "--> exit block" 
    > 
    <PRINC " END"> 
> 
    <TEST-REPEAT>  ;  "START 123 END"
```


### REPLACE-DEFINITION
```zil
<REPLACE-DEFINITION MY-ROUTINE 
     <ROUTINE MY-ROUTINE ()  
        <TELL "Replaced version of MY-ROUTINE" CR> 
    > 
> 
<DEFAULT-DEFINITION MY-ROUTINE 
    <ROUTINE MY-ROUTINE ()  
        <TELL "Original version of MY-ROUTINE" CR> 
    > 
> 
<MY-ROUTINE>  ;  "Replaced version of MY-ROUTINE"
```


### REST
```zil
<SETG STRUCT1 [1 2 3 4]>  ;  STRUCT1 = [1 2 3 4]
<SETG STRUCT2 <REST ,STRUCT1>>  ;  STRUCT2 = [2 3 4]
<PUT ,STRUCT2 1 5>  ;  STRUCT1 = [1 5 3 4], STRUCT2 = [5 3 4]
```


### RETURN
```zil
<PROG () <RETURN>>  ;  T
<PROG ACT ()
    <PROG () <RETURN 42 .ACT>>
<RETURN 43>> ;"Never reached"  -->  42
```


### ROOM
```zil
<ROOM INSIDE-HOUSE
    (DESC "Inside House")
    (IN ROOMS)
    (LDESC
"You are standing inside the rotting house. The house is
  sparsely furnished, in fact not at all. On one wall is
  positioned a sign. Beside the sign is a button, and an open
  trap-door is placed on the floor. The exit is west
  and there is a walk-in closet in the eastern wall.")
(UP "You have yet to master the art of flying.")
(EAST TO CLOSET)
(WEST TO OUTSIDE-HOUSE IF FRONT-DOOR-FLAG ELSE ,MSG-025)
(DOWN PER TRAP-DOOR-F)
(ACTION INSIDE-HOUSE-F)
(FLAGS LIGHTBIT NDUNGEONBIT)
(THINGS (<>) (BUTTON) LIGHTBUTTON-F
                 (<>) (SIGN) HOUSE-SIGN-F
                 (<>) (HOUSE FLOOR CLOSET KEYHOLE) STANDARD-F)
(GLOBAL FRONT-DOOR)>
```


### ROOT
```zil
<ROOT>
```


### ROUTINE
```zil
;"Move all child objects from object src to object dst" 
    <ROUTINE MOVE-INVENTORY (SRC DST "AUX" X N) 
        <SET X <FIRST? .SRC>> 
        <REPEAT () 
            <COND (.X 
                <SET N <NEXT? .X>> 
                <MOVE .X .DST> 
                <SET X .N>) 
            (T <RETURN>)>>>
```


### ROUTINE-FLAGS
```zil
<ROUTINE-FLAGS CLEAN-STACK?>
```


### SET
```zil
MDL: <PROG (X) <SET X 5> <RETURN .X>>  ;  Returns 5 after setting X.
Zapf: <SET MYVAR 42>  ;  Store 42 in local variable MYVAR
```


### SET-DEFSTRUCT-FILE-DEFAULTS
```zil
<SET-DEFSTRUCT-FILE-DEFAULTS ('NTH GETB) ('PUT PUTB)
    ('START-OFFSET 0) 'NODECL ('INIT-ARGS (BYTE))>
<DEFSTRUCT B-TBL TABLE (B-TBL-X FIX 65) (B-TBL-Y FIX 111)>
<MAKE-B-TBL>  ;  #B-TBL %<TABLE (BYTE) 65 111>
<B-TBL-Y <MAKE-B-TBL>>  ;  111
```


### SETG
```zil
MDL/Zapf: <SETG MYVAR 42>  ;  Store 42 in global atom MYVAR
```


### SETG20
```zil
<SETG20 MYVAR 42> ; Store 42 in global atom MYVAR
```


### SORT
```zil
<SORT <> [3 4 2 1]>  ;  [1 2 3 4]
<SET V [1 MONEY 2 SHOW 3 READY 4 GO]>
<SORT <> .V 2 1>  ;  [4 GO 1 MONEY 3 READY 2 SHOW]
<SORT ,L? .V 2>  ;  [4 GO 3 READY 2 SHOW 1 MONEY]
<SET V [1 MONEY 2 SHOW 3 READY 4 GO]>
<SORT <> [5 1 6 3 7 2 8 4] 1 0 .V 1>
.V  ;  [MONEY READY SHOW GO 1 2 3 4]
```


### SPNAME
```zil
<SPNAME atom>
```


### STRING
```zil
<STRING !\A <ASCII 66> "CD"> ; "ABCD"
```


### STRUCTURED?
```zil
<STRUCTURED? <LIST 1 2 3>>  ;  T
<STRUCTURED? <TABLE 1 2 3>>  ;  #FALSE
```


### SUBSTRUC
```zil
<SUBSTRUC "ABCD" 1 2>

<SETG STR1 "EEEEEE">  ;  "BC"
<SUBSTRUC "ABCD" 1 2 ,STR1>  ;  STR1 = "BCEEEEEE"
```


### SUPPRESS-WARNINGS?
```zil
;  "Examples must be compiled with -w, otherwise warnings is always suppressed."

;  "Compiles with warnings"
<SUPPRESS-WARNINGS? NONE>
<GLOBAL X 5>
<ROUTINE GO () <TELL N .X>>

;  "Compiles with suppressed warnings"
<SUPPRESS-WARNINGS? ALL>
<GLOBAL X 5>
<ROUTINE GO () <TELL N .X>>

;  "Compiles with suppressed warnings"
<SUPPRESS-WARNINGS? "ZIL0204">
<GLOBAL X 5>
<ROUTINE GO () <TELL N .X>>
```


### TABLE
```zil
<TABLE 1 2 3 4>
|  Element 0 WORD | Element 1 WORD | Element 2 WORD | Element 3 WORD |
| --- | --- | --- | --- |
| 1 | 2 | 3 | 4 |

<TABLE (BYTE LENGTH) 1 2 3 4>
|  Element 0 BYTE | Element 1 BYTE | Element 2 BYTE | Element 3 BYTE | Element 4 BYTE |
| --- | --- | --- | --- |
| 4 | 1 | 2 | 3 | 4 |
```


### TELL-TOKENS
```zil
<TELL-TOKENS
(CR CRLF)  <CRLF>
(N NUM) *  <PRINTN .X>
(C CHAR CHR) * <PRINTC .X>
(D DESC) * <PRINTD .X>
(A AN) *  <PRINTA .X>
THE *  <THE-PRINT .X>
CTHE *  <CTHE-PRINT .X>
THEO   <THE-PRINT>
CTHEO  <CTHE-PRINT>
CTHEI  <CTHEI-PRINT>
THEI   <THEI-PRINT>>
```


### TIME
```zil
<TIME>
```


### TOP
```zil
<SETG STRUCT1 [1 2 3 4 5]>  ;  STRUCT1 = [1 2 3 4 5]
<SETG STRUCT2 <REST ,STRUCT1 2>>  ;  STRUCT2 = [3 4 5]
<TOP ,STRUCT2>  ;  STRUCT2 = [1 2 3 4 5]
```


### TUPLE
```zil
<DEFINE MY+ ("TUPLE" T)
<REPEAT ((M 0))
<COND (<EMPTY? .T> <RETURN .M>)>
<SET M <+ .M <1 .T>>>
<SET T <REST .T>>
> 
>
<MY+ 1 2 3>  ;  6
<MY+ 4 5>  ;  9
<TYPE <TUPLE 1 2 3>>  ;  VECTOR (in ZILF!), TUPLE (in MDL)
```


### TYPE
```zil
<TYPE !\A>  ;  CHARACTER
<TYPE <+1 2>>  ;  FIX
<TYPE #BYTE 42>  ;  BYTE
```


### TYPE?
```zil
<TYPE? !\A CHARACTER FIX>  ;  CHARACTER
<TYPE? <+1 2> CHARACTER FIX>  ;  FIX
<TYPE? #BYTE 42 CHARACTER FIX>  ;  #FALSE ()
```


### TYPEPRIM
```zil
<TYPEPRIM CHARACTER>  ;  FIX
<TYPEPRIM FORM>  ;  LIST
<TYPEPRIM BYTE>  ;  FIX
```


### UNASSIGN
```zil
<SET X 1>
<ASSIGNED? X>  ;  True
<UNASSIGN X>
<ASSIGNED? X>  ;  False
```


### UNPARSE
```zil
<UNPARSE 123>  ;  "123"
<UNPARSE <+ 1 2>>  ;  "3"
<UNPARSE FOO>  ;  "FOO"
<UNPARSE <ATOM "FOO">>  ;  "FOO!-#FALSE ()"
<PNAME <ATOM "FOO">>  ;  "FOO"
```


### USE
```zil
<USE "FOOFOO">  ;  "Searches for file "foofoo.zil" which contains the definition for <PACKAGE "FOOFOO"> ..."
```


### USE-WHEN
```zil
<PACKAGE "FOO">
<SETG AAAA 1234>
<ENTRY AAAA>
<ENDPACKAGE>
<GASSIGNED? AAAA>  ;  #FALSE
<REMOVE AAAA>  ;  "Secure that ATOM not on any OBLIST"
<USE-WHEN <=? 1 2> "FOO">
<GASSIGNED? AAAA>  ;  #FALSE
<REMOVE AAAA>  ;  "Secure that ATOM not on any OBLIST"
<USE-WHEN <=? 1 1> "FOO">
,AAAA  ;  1234
```


### VALID-TYPE?
```zil
<VALID-TYPE? VECTOR>  ;  VECTOR
<VALID-TYPE? FOO>  ;  #FALSE
<NEWTYPE FOO FIX> 
<VALID-TYPE? FOO>  ;  FOO
```


### VALUE
```zil
;  MDL
<SETG X 3>
<SET X 4>
<VALUE X>  ;  4
<UNASSIGN X>
<VALUE X>  ;  3

;  Zapf
<VALUE X>  ;  Loads local or global variable X. Recommended to use LVAL or GVAL instead (.X or ,X)
```


### VECTOR
```zil
<VECTOR 1 2 "AB" !\C>  ;  [1 2 "AB" !\C]
[1 2 "AB" !\C]  ;  [1 2 "AB" !\C]

;  VECTOR (in ZILF)
;  UVECTOR (in MDL)
<TYPE ![1 2 3!]>
```


### VERSION
```zil
<VERSION XZIP>  ;  "Target Z-machine version 5"
<VERSION 8>  ;  "Target Z-machine version 8"
<VERSION ZIP TIME>  ;  "Target Z-machine version 3 with hh:mm"
<ROUTINE GO ()
  <SETG SCORE 13>;"Game starting 13:30"
  <SETG MOVES 30>
>
```


### VERSION?
```zil
;  Compile-time (outside ROUTINE)
<VERSION?
  (ZIP <ROUTINE RTN-ZIP () ...>)
  (XZIP <ROUTINE RTN-XZIP () ...>)
  (ELSE <ROUTINE RTN-OTHER () ...>)>

;  Runtime (inside ROUTINE)
<VERSION?
  (ZIP <SET X 1> <SET Y 1>)
  (XZIP <SET X 2> <SET Y 2>)
  (ELSE <SET X 3> <SET Y 2>)>
```


### WARN-AS-ERROR?
```zil
;"Compiles with warning [ZIL0204]"
<WARN-AS-ERROR? <>>
<GLOBAL X 5>
<ROUTINE GO () <TELL N .X>>

;"Don’t compile with error [ZIL0204]"
<WARN-AS-ERROR? T>
<GLOBAL X 5>
<ROUTINE GO () <TELL N .X>>
```


### XORB
```zil
<XORB 250 245>  ;  11111010 XOR 11110101 = 00001111 (15)
```


### ZGET
```zil
<ZGET <TABLE 0 1 2 3> 2>  ;  2
```


### ZIP-OPTIONS
```zil
;  Example (From zillib/parser.zil in ZILF 0.9): 
;  Use UNDO and COLOR if version is 5+
<VERSION?
  (ZIP)
  (EZIP)
  (ELSE <ZIP-OPTIONS UNDO COLOR>)>
```


### ZPUT
```zil
<ZPUT ,MYTABLE 1 123>  ;  Stores 123 at position 1 in MYTABLE
```


### ZREST
```zil
<SETG TBL1 <TABLE 1 2 3 4>>  ;  TBL1 = [1 2 3 4]

;  Move 2 because WORD-table!
<SETG TBL2 <ZREST ,TBL1 2>>  ;  TBL2 = [2 3 4]

<ZPUT ,TBL2 0 5>  ;  TBL1 = [1 5 3 4], TBL2 = [5 3 4]
```


### ZSTART
```zil
<ZSTART MAIN>  ;  Starts with ROUTINE MAIN instead of GO
```


## Z-Code Built-ins

### *
```zil
<* 2 3 4>  ;  24
```


### +
```zil
<+ 2 3 4>  ;  9
```


### -
```zil
<- 8 3 4>  ;  1
<- 5>  ;  -5
```


### 0?
```zil
<0? <- 1 1>>  ;  TRUE
```


### 1?
```zil
<1? <- 2 1>>  ;  TRUE
```


### ==?
```zil
<SET X 1>
<==? .X 1>  ;  True
<SET X (1 2 3)>
<==? .X (1 2 3)>  ;  False
<==? "Hello" "Hello">  ;  True (in ZILF, unlike classic MDL)
```


### =?
```zil
<=? 1 1>  ;  TRUE
<=? 1 2 1>  ;  TRUE
```


### AGAIN
```zil
;  MDL example with automatic PROG activation
<DEFINE TEST-AUTO-ACT ()
    <PROG ((X 0))
        <SET X <+ .X 1>>
        <PRIN1 .X>
        <COND (<=? .X 5> <RETURN T>)>
        <AGAIN>>>

;  Z-code example restarting a ROUTINE (X keeps value without default)
<ROUTINE TEST-AGAIN-1 ("AUX" X)
    <SET X <+ .X 1>>
    <TELL N .X " ">
    <COND (<=? .X 5> <RETURN>)>
    <AGAIN>>
;  <TEST-AGAIN-1>  ;  "1 2 3 4 5"

;  Z-code example restarting a named BIND block
<ROUTINE TEST-AGAIN-3 ()
    <BIND ACT1 ((X 0))
        <SET X <+ .X 1>>
        <TELL N .X " ">
        <COND (<=? .X 5> <RETURN>)>
        <AGAIN .ACT1>>>
```


### AND
```zil
<AND <=? 1 1> <N=? 1 2>>  ;  True
<AND <=? 1 2> <SET X 2>>  ;  X never set to 2 because first predicate evaluates to false
<SET X <AND 1 2 3 0 4>>  ;  X is set to 4 (outside routine in MDL) or 0 (inside routine in Z-code)
<SET X <AND 1 2 3 <> 4>>  ;  X is set to #FALSE
<SET X <AND 1 4 3 2>>  ;  X is set to 2
```


### ANDB
```zil
<ANDB 33 96>  ;  32
<ANDB 33 96 64>  ;  0
```


### APPLY
```zil
<GLOBAL MYROUTINES <LTABLE ROUTINE1 ROUTINE2>>
...
<APPLY <GET ,MYROUTINES 1> .X>  ;  <ROUTINE1 .X>
<APPLY <GET ,MYROUTINES 2> .X>  ;  <ROUTINE2 .X>
<APPLY <GETP .OBJECT ,P?ACTION>>  ;  Call ACTION-routine on OBJECT
```


### ASH
```zil
<ASH 4 1>  ;  8
<ASH 4 -2>  ;  1
```


### ASSIGNED?
```zil
<ROUTINE TEST("OPT" X)
<COND (<ASSIGNED? X>
  <TELL "X is assigned." CR>
)
(ELSE
  <TELL "X is not assigned." CR>
)>
>

<TEST>  ;  X is not assigned.
<TEST 1>  ; X is assigned.
```


### BACK
```zil
<GLOBAL TBL1 <TABLE 1 2 3 4>>  ;  TBL1 = [1 2 3 4]
<GLOBAL TBL2 <REST ,TBL1 4>>  ;  TBL2 = [3 4] Move 4 because WORD-table!
<SETG TBL2 <BACK ,TBL2 2>>  ;  TBL2 = [2 3 4]
```


### BAND
```zil
<BAND 33 96>  ;  32
<BAND 33 96 64>  ;  0
```


### BCOM
```zil
<BCOM #2 0000111100001111>  ;  #2 1111000011110000
```


### BIND
```zil
<BIND ((X 1)) #DECL ((X) FIX)  
<BIND ((X 2)) <PRIN1 .X>> <PRIN1 .X>>  ;  "21"

<DEFINE TEST-BIND-AS-REPEAT () 
    <PRINC "START "> 
    <BIND ACT ((X 0)) 
        <SET X <+ .X 1>> 
        <PRIN1 .X> 
        <COND (<=? .X 3> <RETURN T .ACT>)>  ;  "--> exit block"
        <AGAIN .ACT>  ;  "--> repeat"
    >
    <PRINC " END">
>
<TEST-BIND-AS-REPEAT>  ;  "START 123 END"
```


### BOR
```zil
<BOR 33 96>  ;  97
<BOR 33 96 64>  ;  97
```


### BTST
```zil
<BTST 64 64>  ;  TRUE
<BTST 64 63>  ;  FALSE
<BTST 97 33>  ;  TRUE
```


### BUFOUT
```zil
<BUFOUT <>>  ;  Turns off buffering(disables word-wrap)
<BUFOUT T>  ;  Turns on buffering
```


### CATCH
```zil
<SETG CATCH-POINT <CATCH>>  ;  Saves the current stack fram in global variable.
```


### CHECKU
```zil
<CHECKU 65> ;  3
```


### CLEAR
```zil
<CLEAR 0>  ;  Clears window 0 (the "main"-window)
```


### COLOR
```zil
<COLOR 2 9>  ;  Set black text against white background
```


### COND
```zil
;  SWITCH style
<COND
  (<=? .SWITCH 1>
    <TELL "Variable SWITCH = 1" CR>)
  (<=? .SWITCH 2>
    <TELL "Variable SWITCH = 2" CR>)
  (<=? .SWITCH 3>
    <TELL "Variable SWITCH = 3" CR>)
  (T
    <TELL "Variable SWITCH not in (1 2 3)" CR>)
>

;  IF-THEN-ELSE style

<COND (<AND <=? 1 1> <=? 2 2>>
  <TELL "THEN <...>" CR>
)
  (ELSE  ;  "Or T"
  <TELL "ELSE <...>" CR>
)>

;  COND evaluates each condition in turn and executes the expressions directly after the first condition that evaluates to true. ELSE is an alias for T so if the first condition is false the second is always true and is executed.

;  Note that only one of the (conditions expressions …)is executed, the conditions after a condition that evaluates to true is skipped.

<COND
  (T
    <TELL "Variable SWITCH not in (1 2 3)" CR>)
  (<=? .SWITCH 1>
    <TELL "Variable SWITCH = 1" CR>)
  (<=? .SWITCH 2>
    <TELL "Variable SWITCH = 2" CR>)
  (<=? .SWITCH 3>
    <TELL "Variable SWITCH = 3" CR>)
>

;  In this case conditions for 1, 2 & 3 is never executed and should result in a compiler warning.
<COND
  (T
    <TELL "Variable SWITCH not in (1 2 3)" CR>)
  (<=? .SWITCH 1>
    <TELL "Variable SWITCH = 1" CR>)
  (<=? .SWITCH 2>
    <TELL "Variable SWITCH = 2" CR>)
  (<=? .SWITCH 3>
    <TELL "Variable SWITCH = 3" CR>)
>
```


### COPYT
```zil
<GLOBAL TABLE1 <TABLE 1 2 3>> 
<GLOBAL TABLE2 <TABLE 0 0 0>> 
<ROUTINE TEST-COPYT() 
  <COPYT ,TABLE1 ,TABLE2 6> 
  <GET ,TABLE2 2> 
> 
<TEST-COPYT>  ;  3
```


### CRLF
```zil
<CRLF>  ;  "Moves cursor to position 1 on new line"
```


### CURGET
```zil
<GLOBAL CURTABLE <TABLE 0 0>>
<ROUTINE TEST-CURGET ()
  <CURGET ,CURTABLE>
>

<TEST-CURGET>  ;  Puts current row and column in CURTABLE
```


### CURSET
```zil
<CURSET 1 1>  ;  Move cursor to upper left corner in current window
```


### DCLEAR
```zil
<DCLEAR 1 1 1>  ;  Clears picture 1
```


### DEC
```zil
<ROUTINE TEST-DEC (X) <DEC .X>>
<TEST-DEC 45>  ;  44
<TEST-DEC 0>  ;  -1
```


### DIRIN
```zil
<DIRIN 0>  ;  True and select input stream keyboard
```


### DIROUT
```zil
<DIROUT 2>  ;  Turns on output to transcript file
<DIROUT -2>  ;  Turns off output to transcript file
<DIROUT 3 ,MYTABLE>  ;  Turns on output to table
<DIROUT -3>  ;  Turns off output to table
```


### DISPLAY
```zil
<DISPLAY 1>  ;  Draws picture 1 at current cursor position
```


### DIV
```zil
</ 20 5 2>  ;  2
```


### DLESS?
```zil
<ROUTINE TEST-DLESS? (X)  
  <PRINTN <DLESS? X 100>> 
  <CRLF>  
  <PRINTN .X> 
> 

<TEST-DLESS? 101>  ;  "0\n100"
```


### DO
```zil
<ROUTINE GO ()
    <TEST-PASCAL-STYLE>
    <TEST-C-STYLE>
    <TEST-MIXED-STYLE>
    <QUIT>>

<CONSTANT C-ONE 1>
<CONSTANT C-TEN 10>

<ROUTINE TEST-PASCAL-STYLE ("AUX" (ONE 1) (TEN 10))
    <TELL "== Pascal style ==" CR>

    <TELL "Counting from 1 to 10...">
    ;"1 2 3 4 5 6 7 8 9 10"
    <DO (I 1 10)
        (END <CRLF>)
        <TELL " " N .I>>
    
    <TELL "Counting from 1 to 10 with step 2...">
    ;"1 3 5 7 9"
    <DO (I 1 10 2)
        (END <CRLF>)
        <TELL " " N .I>>
      
    <TELL "Counting from 10 to 1...">
    ;"10 9 8 7 6 5 4 3 2 1"
    <DO (I 10 1)
        (END <CRLF>)
        <TELL " " N .I>>

    <TELL "Counting from 10 to 1 with step -2...">
    ;"10 8 6 4 2"
    <DO (I 10 1 -2)
        (END <CRLF>)
        <TELL " " N .I>>

    <TELL "Counting from .ONE to .TEN...">
    ;"1 2 3 4 5 6 7 8 9 10"
    <DO (I .ONE .TEN)
        (END <CRLF>)
        <TELL " " N .I>>
      
    <TELL "Counting from .TEN to .ONE...">
    ;"10"
    ;"Since the loop bounds aren't FIXes (numeric   
    literals), ZILF doesn't know the loop is meant   
    to count down, and it compiles a loop that counts   
    up and exits after the first iteration. A DO loop   
    whose condition is a constant or simple FORM always   
    runs at least once."
    <DO (I .TEN .ONE)
        (END <CRLF>)
        <TELL " " N .I>>

    <TELL "Counting from 10 to .ONE...">
    ;"10"
    ;"See above."
    <DO (I 10 .ONE)
        (END <CRLF>)
        <TELL " " N .I>>

    <TELL "Counting from .TEN to 1...">
    ;"10"
    ;"See above."
    <DO (I .TEN 1)
        (END <CRLF>)
        <TELL " " N .I>>

    <TELL "Counting from .TEN to .ONE with step -1...">
    ;"10 9 8 7 6 5 4 3 2 1"
    <DO (I .TEN .ONE -1)
        (END <CRLF>)
        <TELL " " N .I>>

    <TELL "Counting from ,C-TEN to ,C-ONE...">
    ;"10"
    ;"Even defining the loop bounds as CONSTANTs won't   
    tell ZILF that the loop needs to run backwards."
    <DO (I ,C-TEN ,C-ONE)
        (END <CRLF>)
        <TELL " " N .I>>

    <TELL "Counting from %,C-TEN to %,C-ONE...">
    ;"10 9 8 7 5 4 3 2 1"
    ;"The % forces ,C-TEN to be evaluated at read time,   
    so the loop bounds are specified as FIXes, allowing   
    ZILF to determine that the loop runs backwards."
    <DO (I %,C-TEN %,C-ONE)
        (END <CRLF>)
        <TELL " " N .I>>

    <CRLF>>

<OBJECT DESK
    (DESC "desk")>

<OBJECT MONITOR
    (DESC "monitor")
    (LOC DESK)>

<OBJECT KEYBOARD
    (DESC "keyboard")
    (LOC DESK)>

<OBJECT MOUSE
    (DESC "mouse")
    (LOC DESK)>

<ROUTINE TEST-C-STYLE ()
    <TELL "== C style ==" CR>

    <TELL "Counting from 10 down to 1...">
    ;"10 9 8 7 6 5 4 3 2 1"
    <DO (I 10 <L? .I 1> <- .I 1>)
        (END <CRLF>)
        <TELL " " N .I>>
      
    <TELL "Counting from 10 up (!) to 1...">
    ;""
    ;"Nothing is printed, because the exit condition   
    is initially true. A DO loop whose condition is   
    a complex FORM can exit before the first iteration."
    <DO (I 10 <G? .I 1> <+ .I 1>)
        (END <CRLF>)
        <TELL " " N .I>>
      
    <TELL "On the desk:">
    ;"monitor mouse keyboard"
    <DO (I <FIRST? ,DESK> <NOT .I> <NEXT? .I>)
        (END <CRLF>)
        <TELL " " D .I>>
      
    <CRLF>>

<ROUTINE TEST-MIXED-STYLE ()
    <TELL "== Mixed ==" CR>
      
    <TELL "Powers of 2 up to 1000:">
    ;"1 2 4 8 16 32 64 128 256 512"
    <DO (I 1 1000 <* .I 2>)
        (END <CRLF>)
        <TELL " " N .I>>
      
    <CRLF>>
```


### ERASE
```zil
<ERASE 1>  ;  Clears from cursor to end of line
```


### F?
```zil
<F? <=? 1 1>>  ;  False
<F? <=? 1 2>>  ;  True
```


### FCLEAR
```zil
<FCLEAR ,TRAP-DOOR ,OPENBIT>  ;  Marks the trap-door as closed
```


### FIRST?
```zil
<SET RM <FIRST? ,ROOMS>>  ;  Sets RM to first object in ROOMS. Also evaluates to true (all values not 0 is true)
```


### FONT
```zil
<FONT 4>  ;  Sets fixed-pitch font. In versions 3-4, this is done by setting bit 1 of Flags 2 in header <PUT 0 8 <BOR <GET 0 8> 2>>
```


### FSET
```zil
<FSET ,TRAP-DOOR ,OPENBIT> --> Marks the trap-door as open
```


### FSET?
```zil
<FSET? ,TRAP-DOOR ,OPENBIT>  ;  True if OPENBIT is set
```


### FSTACK
```zil
<PUSH 123> <PUSH 0> <PUSH 0> <PUSH 0> <FSTACK 3> <POP>  ;  123
```


### G=?
```zil
<G=? 5 4>  ;  T
<G=? 5 5>  ;  T
```


### GET
```zil
<GET <TABLE 0 1 2 3> 2>  ;  2
```


### GETB
```zil
<GETB <TABLE (BYTE) !\A !\B !\C !\D> 2>  ;  !\C
```


### GETP
```zil
<OBJECT MYOBJ (MYPROP 123)>
<GETP ,MYOBJ ,P?MYPROP>  ;  123
```


### GETPT
```zil
<OBJECT MYOBJ (MYPROP 123)>
<GET <GETPT ,MYOBJ ,P?MYPROP> 0>  ;  123
<GETPT ,MYOBJ ,P?MYPROP2>  ;  0
```


### GRTR?
```zil
<GRTR? 5 4>  ;  T
<GRTR? 4 5>  ;  <>
```


### GVAL
```zil
<SETG X 5>
<GVAL X>  ;  5 
,X  ;  5
```


### HLIGHT
```zil
<HLIGHT 2>  ;  Set font to bold
```


### IFFLAG
```zil
<COMPILATION-FLAG MYFLAG <>>
<IFFLAG (MYFLAG <SETG FOO "NOT OFF">) (T <SETG FOO "OFF">)>
,FOO  ;  "OFF"
```


### IGRTR?
```zil
<ROUTINE TEST-IGRTR? (X)
  <PRINTN <IGRTR? X 100>>
  <CRLF>
  <PRINTN .X>
>

<TEST-IGRTR? 100>  ;  "1\n101"
<TEST-IGRTR? 99>  ;  "0\n100"
```


### IN?
```zil
<OBJECT ANIMAL>
<OBJECT CAT (LOC ANIMAL)>
<IN? ,CAT ,ANIMAL>  ;  T
<IN? ,ANIMAL ,CAT>  ;  <>
```


### INC
```zil
<GLOBAL X 5>
<INC ,X>  ;  X = 6
```


### INPUT
```zil
<INPUT 1>  ;  Wait for keypress

<ROUTINE WAIT-TWO-SECONDS ()
    <INPUT 1 20 ABORT-WAIT>
> 
 
<ROUTINE ABORT-WAIT () <RETURN T>>
 
;  Pause two seconds (if not interrupted by a keypress from the keyboard
<WAIT-TWO-SECONDS>
```


### INTBL?
```zil
<T? <INTBL? 3 <TABLE 1 2 3 4> 4>>  ;  T
<T? <INTBL? 6 <TABLE 1 2 3 4> 4>>  ;  #FALSE

;  "Search byte-table with record length 3 (ver 5, 7-)"
<T? <INTBL? 8 <TABLE (BYTE) 2 0 1 4 0 1 8 0 1> 9 3>>  ;  T
<T? <INTBL? 1 <TABLE (BYTE) 2 0 1 4 0 1 8 0 1> 9 3>>  ;  <>

;  "Search word-table with record length 3 (ver 5, 7-)"
<T? <INTBL? 8 <TABLE 2 0 1 4 0 1 8 0 1> 9 131>>  ;  T
<T? <INTBL? 1 <TABLE 2 0 1 4 0 1 8 0 1> 9 131>>  ;  <>
```


### IRESTORE
```zil
<IRESTORE>
```


### ISAVE
```zil
<ISAVE>
```


### ITABLE
```zil
<ITABLE 3>  ;  [0 0 0 0 0 0] (3x#WORD)
<ITABLE 3 1>  ;  [0 1 0 1 0 1] (3x#WORD)
<ITABLE WORD 3 1>  ;  [0 3 0 1 0 1 0 1] (#WORD + 3x#WORD)
<ITABLE 3 (BYTE) 1>  ;  [1 1 1] (3x#BYTE)
<ITABLE 3 (LENGTH BYTE) 1>  ;  [3 1 1 1] (#BYTE + 3x#BYTE)
<ITABLE BYTE 3 1>  ;  [3 0 1 0 1 0 1] (#BYTE + 3x#WORD)
<ITABLE 3 (LEXV) 1 2 3>  ;  [0 1 2 3 0 1 2 3 0 1 2 3] (3x(#WORD #BYTE #BYTE))
<ITABLE 3 (LENGTH LEXV) 1 2 3>  ;  [0 9 0 1 2 3 0 1 2 3 0 1 2 3] (#WORD + 3x(#WORD #BYTE #BYTE))
```


### L=?
```zil
<L=? 5 4>  ;  <>
<L=? 5 5>  ;  T
```


### LESS?
```zil
<LESS? 5 4>  ;  <>
<LESS? 4 5>  ;  T
```


### LEX
```zil
<GLOBAL TEXTBUF <TABLE (BYTE) !\c !\a !\t>>
<GLOBAL PARSEBUF <ITABLE 1 (LEXV) 0 0>>
<OBJECT CAT (SYNONYM CAT)>
<LEX ,TEXTBUF ,PARSEBUF>
<PRINTB <GET ,PARSEBUF 1>>  ;  "cat"
```


### LOC
```zil
<OBJECT ANIMAL>
<OBJECT CAT (LOC ANIMAL)>

<=? <LOC ,CAT> ,ANIMAL>  ;  T
<LOC ,ANIMAL>  ;  0
```


### LOWCORE
```zil
;  Monospace bit (bit 1) in flags 2 is set
<LOWCORE FLAGS <BOR <LOWCORE FLAGS> 2>>

;  Do the same as above
<PUT 0 8 <BOR <GET 0 8> 2>>
;  Now print the 11 lower bytes in releaseid
<PRINTN <BAND <LOWCORE RELEASEID> *3777*>>
```


### LOWCORE-TABLE
```zil
;  Reads 6 bytes from SERIAL and print each byte as character 
<LOWCORE-TABLE SERIAL 6 PRINTC>
```


### LSH
```zil
<LSH 4 1>  ;  8 
<LSH 4 -2>  ;  1
```


### LVAL
```zil
<SET X 5> 
<LVAL X>  ;  5
.X  ;  5
```


### MAP-CONTENTS
```zil
<OBJECT SURVIVAL-KIT
(DESC "adventure survival kit") (WEIGHT 10)>
<OBJECT SWORD
(IN SURVIVAL-KIT) (DESC "sword") (WEIGHT 10)>
<OBJECT LAMP
 (IN SURVIVAL-KIT) (DESC "brass lamp") (WEIGHT 5)>
<OBJECT SPOON
 (IN SURVIVAL-KIT) (DESC "chrome spoon") (WEIGHT 2)>

<ROUTINE TEST-MAP-CONTENTS ()
    <TELL "Your " D ,SURVIVAL-KIT " contains:" CR>
    <MAP-CONTENTS (F ,SURVIVAL-KIT)
        <TELL "    a " D .F CR>
    >

    <TELL "Your " D ,SURVIVAL-KIT " contains:" CR>
    <MAP-CONTENTS (F N ,SURVIVAL-KIT)
        <TELL "    a " D .F >
        <COND (.N <TELL " (next item is the " D .N ")">)>
        <TELL CR>
    >

    <BIND ((W 0))
        <SET W <GETP ,SURVIVAL-KIT ,P?WEIGHT>>
        <MAP-CONTENTS (F ,SURVIVAL-KIT)
            (END <TELL "Total weight is = " N .W CR>)
            <SET W <+ .W <GETP .F ,P?WEIGHT>>>
        >
    >
>

<TEST-MAP-CONTENTS>
;  Your adventure survival kit contains: 
;      a sword
;      a chrome spoon
;      a brass lamp
;  Your adventure survival kit contains:
;          a sword (next item is the chrome spoon)
;          a chrome spoon (next item is the brass lamp)
;          a brass lamp
;  Total weight is = 27
```


### MAP-DIRECTIONS
```zil
<DIRECTIONS NORTH SOUTH EAST WEST>
 <OBJECT CENTER (DESC "center room")
      (NORTH TO N-ROOM)
      (WEST TO W-ROOM)>
 <OBJECT N-ROOM (DESC "north room")>
 <OBJECT W-ROOM (DESC "west room")>

 <ROUTINE TEST-MAP-DIRECTIONS ()
      <TELL "You're in the " D ,CENTER>
  <TELL CR "Obvious exits:" CR>
      <MAP-DIRECTIONS (D P ,CENTER)
          (END <TELL "Room description done." CR>)
          <COND (<EQUAL? .D ,P?NORTH> <TELL "    North">)
                 (<EQUAL? .D ,P?SOUTH> <TELL "    South">)
                 (<EQUAL? .D ,P?EAST> <TELL "    East">)
                 (<EQUAL? .D ,P?WEST> <TELL "    West">)
          >
          <VERSION?
              (ZIP <TELL " to the " D <GETB .P ,REXIT> CR>)
              (ELSE <TELL " to the " D <GET .P ,REXIT> CR>)
          >
      >
 >
```


### MARGIN
```zil
<MARGIN 1 1>  ;  set 1 pixel margin in window 0
```


### MENU
```zil
;  Example from Journey
<GLOBAL MAC-SPECIAL-MENU 
    <LTABLE <TABLE (STRING LENGTH) "Journey"> 
        <TABLE (STRING LENGTH) "Essences"> 
        <TABLE (STRING LENGTH) "No Defaults">>> 
... 
<MENU 3 ,MAC-SPECIAL-MENU>
```


### MOD
```zil
<MOD 15 4>  ;  3
<MOD -15 4>  ;  -3
<MOD -15 -4>  ;  -3
<MOD 15 -4>  ;  3
```


### MOUSE-INFO
```zil
; Example (from Journey)

<GLOBAL MOUSE-INFO-TBL <TABLE 0 0 0 0>>
...
<MOUSE-INFO ,MOUSE-INFO-TBL>
```


### MOUSE-LIMIT
```zil
<MOUSE-LIMIT 1>  ;  Mouse constrained to window 1
```


### MOVE
```zil
<OBJECT ANIMAL>
<OBJECT CAT>
<MOVE ,CAT ,ANIMAL>
<IN? ,CAT ,ANIMAL>  ;  T
```


### N==?
```zil
<SET X 1>
<N==? .X 1>  ;  False
<SET X (1 2 3)>
<N==? .X (1 2 3)>  ;  True
```


### N=?
```zil
<N=? 1 1>  ;  FALSE
<N=? 1 2>  ;  TRUE
```


### NEXT?
```zil
<OBJECT ANIMAL>
<OBJECT CAT>
<OBJECT DOG>
<MOVE ,CAT ,ANIMAL>
<MOVE ,DOG ,ANIMAL>
<=? <NEXT? ,DOG> ,CAT>  ;  T
```


### NEXTP
```zil
<OBJECT MYOBJ (FOO 123) (BAR 456)>

<=? <NEXTP ,MYOBJ 0> P?FOO>  ;  T
<=? <NEXTP ,MYOBJ P?FOO> P?BAR>  ;  T
<NEXTP ,MYOBJ P?BAR>  ;  0 (false)
```


### NOT
```zil
<NOT <>>  ;  T
<NOT T>  ;  #FALSE <>
<NOT <=? 1 2>>  ;  T (Same as <N=? 1 2>
```


### OR
```zil
<OR <=? 1 2> <=? 1 1>>  ;  True 
 <OR <=? 1 1> <SET X 2>> ;  X is never set to 2 because first predicate evaluates to true 
 <SET X <OR 0 1 2 3>>  ;  X is set to 0 
 <SET X <OR <> 1 2 3>>  ;  X is set to 1
```


### ORB
```zil
<ORB 33 96>  ;  97
<ORB 33 96 64>  ;  97
```


### PICINF
```zil
<GLOBAL MYPIC <ITABLE 2048 0>>
<PICINF 1 ,MYPIC>  ;  Writes picture data into MYPIC
```


### PICSET
```zil
; From Zork Zero
<PICSET ,B-PICSET-TBL>
```


### POP
```zil
<PUSH .FOO>
<SET FOO some-new-value>
;code
<SET FOO <POP>>
```


### PRINT
```zil
<PRINT !\A>  ;  !\A<space>
<PRINT 42>  ; 42<space>
<PRINT "Hello, world!">  ;  "Hello, world!"<space>
<PRINT (1 2 3)>  ;  (1 2 3)<space>
<PRINT <+ 1 2>>  ;  3<space>
```


### PRINTB
```zil
<OBJECT MYOBJECT (SYNONYM HELLO)>

<PRINTB <GETP ,MYOBJECT ,P?SYNONYM>>  ;  "hello"
```


### PRINTC
```zil
<PRINTC 65>  ;  A
```


### PRINTD
```zil
<OBJECT MYOBJECT (DESC "sword")>

<PRINTD ,MYOBJECT>  ;  "sword"
```


### PRINTI
```zil
<PRINTI "Hello, sailor!">  ;  "Hello, sailor!"
```


### PRINTN
```zil
<PRINTN <+ 1 3>>  ;  4
<PRINTN -42>  ;  -42
```


### PRINTR
```zil
<PRINTR "Hello, Sailor!">  ;  "Hello, sailor!\n"
```


### PRINTT
```zil
<GLOBAL MYTEXT <TABLE (STRING) "hansprestige">>

<PRINTT ,MYTEXT 6>  ;   "hanspr\n"
<PRINTT ,MYTEXT 4 3>  ;  "hans\npres\ntige\n"
<PRINTT ,MYTEXT 3 3 1>  ;  "han\npre\ntig\n"
```


### PRINTU
```zil
<PRINTU 65>  ;  A
<PRINTU 196>  ;  Ä
```


### PROG
```zil
<PROG ((X 1)) #DECL ((X) FIX)  
    <PROG ((X 2)) <PRIN1 .X>> <PRIN1 .X>>  ;  "21" 
<DEFINE TEST-PROG-AS-REPEAT ()
    <PRINC "START ">
    <PROG ((X 0))
        <SET X <+ .X 1>>
        <PRIN1 .X>
        <COND (<=? .X 3> <RETURN>)>  ;  "--> exit block"
        <AGAIN>  ;  "--> repeat"
    >
    <PRINC " END">
>
    <TEST-PROG-AS-REPEAT>  ;  "START 123 END"
```


### PTABLE
```zil
<PTABLE 1 2 3 4>
```


### PTSIZE
```zil
<OBJECT MYOBJECT (FOO 1 2 3)>
<PTSIZE <GETPT ,MYOBJECT ,P?FOO>>  ;  6
```


### PUSH
```zil
<PUSH 123>
```


### PUT
```zil
<PUT ,MYTABLE 1 123>  ;  Stores 123 at position 1 in MYTABLE
<PUT 0 8 <BOR <GET 0 8> 2>>  ;  Sets bit 1 in Flags 2 in header (force monospace)
```


### PUTB
```zil
<PUTB ,MYTABLE 1 !\A>  ;  Stores character A at position 1 in MYTABLE
```


### PUTP
```zil
<OBJECT MYOBJ (MYPROP 123)>
<PUTP ,MYOBJ ,P?MYPROP 456>  ;  Stores 456 in property MYPROP on MYOBJ
```


### QUIT
```zil
<QUIT>
```


### RANDOM
```zil
<- <RANDOM 101> 1>  ;  Generates random number between 0-100
```


### READ
```zil
; See The Inform Designer’s Manual (ch. §2.5, p. 44-46) for more details about READ.
<GLOBAL READBUF <ITABLE BYTE 63>> 
<GLOBAL PARSEBUF <ITABLE BYTE 28>> 
<ROUTINE READ-TEST ("AUX" WORDS WLEN WSTART WEND) 
<PUTB ,READBUF 0 60> 
<PUTB ,PARSEBUF 0 6> 
<READ ,READBUF ,PARSEBUF> 
<SET WORDS <GETB ,PARSEBUF 1>>  ;"# of parsed words" 
<DO (I 1 .WORDS) 
  <SET WLEN <GETB .PARSEBUF <* .I 4>>> 
  <SET WSTART <GETB .PARSEBUF <+ <* .I 4> 1>>> 
  <SET WEND <+ .WSTART <- .WLEN 1>>> 
  <TELL "word " N .I " is " N .WLEN " char long. "> 
  <TELL "The word is '"> 
  <DO (J .WSTART .WEND) 
    <PRINTC <GETB .READBUF .J>> ;"To lcase!" 
  > 
  <TELL "'." CR> 
> 
>
```


### REMOVE
```zil
<OBJECT ANIMAL>
<OBJECT CAT (LOC ANIMAL)>
<REMOVE ,CAT>  ;  Detach CAT from ANIMAL
```


### REPEAT
```zil
<REPEAT ((X 1)) #DECL ((X) FIX)  
    <REPEAT ((X 2)) <PRIN1 .X> <RETURN>>  
    <PRIN1 .X> <RETURN>>  ;  "21"
<DEFINE TEST-REPEAT () 
    <PRINC "START "> 
    <REPEAT ((X 0)) 
        <SET X <+ .X 1>> 
        <PRIN1 .X> 
        <COND (<=? .X 3> <RETURN>)>  ;  "--> exit block" 
    > 
    <PRINC " END"> 
> 
    <TEST-REPEAT>  ;  "START 123 END"
```


### REST
```zil
<SETG STRUCT1 [1 2 3 4]>  ;  STRUCT1 = [1 2 3 4]
<SETG STRUCT2 <REST ,STRUCT1>>  ;  STRUCT2 = [2 3 4]
<PUT ,STRUCT2 1 5>  ;  STRUCT1 = [1 5 3 4], STRUCT2 = [5 3 4]
```


### RESTORE
```zil
<ROUTINE SAVE-GAME ("AUX" RESULT)
  <SET RESULT <SAVE>>
  <COND (<=? .RESULT 0> <TELL "Save failed." CR>)>
  <COND (<=? .RESULT 1> <TELL "Save successful." CR>)>
  <COND (<=? .RESULT 2> <TELL "Restore successful." CR>)>
>
<ROUTINE RESTORE-GAME ()
  <RESTORE>
  <TELL "Restore failed." CR>
>
```


### RETURN
```zil
<PROG () <RETURN>>  ;  T
<PROG ACT ()
    <PROG () <RETURN 42 .ACT>>
<RETURN 43>> ;"Never reached"  -->  42
```


### RFALSE
```zil
<RFALSE>
```


### RFATAL
```zil
<RFATAL>
```


### RSTACK
```zil
<PUSH 42>
<RSTACK>  ;  Returns 42
```


### RTRUE
```zil
<RTRUE>
```


### SAVE
```zil
;  Versions 1-4
<SAVE>

;  Version 5-
;  From Zork Zero
<ROUTINE SOFT-SAVE-DEFS ()
    <CLEAR 0>
    <SCREEN 0>
    <COND (<NOT <SAVE ,FKEY-TBL
                             ,FKEYS-STRTABLE-LEN
                             ,DEFS-NAME>>
                    <TELL "Failed.">)>
    <CLEAR 0>
    <SCREEN ,SOFT-WINDOW>
    <RFALSE>>

<ROUTINE SOFT-RESTORE-DEFS ()
    <CLEAR 0>
    <SCREEN 0>
    <COND (<NOT <RESTORE ,FKEY-TBL ,FKEYS-STRTABLE-LEN ,DEFS-NAME>>
                    <TELL "Failed.">)>
    <CLEAR 0>
    <SCREEN ,SOFT-WINDOW>
    <RFALSE>>
```


### SCREEN
```zil
<SPLIT 3>
<SCREEN 1>
<TELL "West of House">  ;  Split screen in 2 (upper screen is 3 rows) 
                                               ;  and write "West of House" in upper screen
```


### SCROLL
```zil
;  From Arthur
<SETG GL-AUTHOR-SIZE <RT-COUNT-LINES ,K-DIROUT-TBL>>
<SET AY <* ,GL-AUTHOR-SIZE ,GL-FONT-Y>>
<SCROLL 0 .AY>
```


### SET
```zil
MDL: <PROG (X) <SET X 5> <RETURN .X>>  ;  Returns 5 after setting X.
Zapf: <SET MYVAR 42>  ;  Store 42 in local variable MYVAR
```


### SETG
```zil
MDL/Zapf: <SETG MYVAR 42>  ;  Store 42 in global atom MYVAR
```


### SHIFT
```zil
<LSH 4 1>  ;  8
<LSH 4 -2>  ;  1
```


### SOUND
```zil
;  From Sherlock
<ROUTINE RT-S-CAB-ARRIVES ()
    <COND (<==? ,CAB-RAMP 0>
        <SOUND ,S-HORSE ,S-START 4>)
        (T
        <SETG CAB-RAMP <- ,CAB-RAMP 1>>
        <SOUND ,S-HORSE ,S-START <- 2 ,CAB-RAMP> 1 RT-S-CAB-ARRIVES>)>>
```


### SPLIT
```zil
<SPLIT 3>
<SCREEN 1>
<TELL "West of House">  ;  Split screen in 2 (upper screen is 3 rows) 
                                               ;  and write "West of House" in upper screen
```


### T?
```zil
<T? <=? 1 1>>  ;  True  
<T? <=? 1 2>>  ;  False
```


### TABLE
```zil
<TABLE 1 2 3 4>
|  Element 0 WORD | Element 1 WORD | Element 2 WORD | Element 3 WORD |
| --- | --- | --- | --- |
| 1 | 2 | 3 | 4 |

<TABLE (BYTE LENGTH) 1 2 3 4>
|  Element 0 BYTE | Element 1 BYTE | Element 2 BYTE | Element 3 BYTE | Element 4 BYTE |
| --- | --- | --- | --- |
| 4 | 1 | 2 | 3 | 4 |
```


### TELL
```zil
<TELL "You have " N ,SCORE " points." CR>  ;  "You have 42 points.\n"
```


### THROW
```zil
<ROUTINE TEST-CATCH ("AUX" X)
    <SET X <CATCH>>
    <THROWER .X>
    123
>

<ROUTINE THROWER (F)
    <THROW 456 .F>
>

<TEST-CATCH>  ;  456
```


### USL
```zil
<USL>
```


### VALUE
```zil
;  MDL
<SETG X 3>
<SET X 4>
<VALUE X>  ;  4
<UNASSIGN X>
<VALUE X>  ;  3

;  Zapf
<VALUE X>  ;  Loads local or global variable X. Recommended to use LVAL or GVAL instead (.X or ,X)
```


### VERIFY
```zil
<VERIFY>
```


### VERSION?
```zil
;  Compile-time (outside ROUTINE)
<VERSION?
  (ZIP <ROUTINE RTN-ZIP () ...>)
  (XZIP <ROUTINE RTN-XZIP () ...>)
  (ELSE <ROUTINE RTN-OTHER () ...>)>

;  Runtime (inside ROUTINE)
<VERSION?
  (ZIP <SET X 1> <SET Y 1>)
  (XZIP <SET X 2> <SET Y 2>)
  (ELSE <SET X 3> <SET Y 2>)>
```


### WINGET
```zil
;  From Shogun
<ROUTINE GO
    <CLEAR -1>
    <SPLIT </ <WINGET 0 ,WHIGH> 4>>
    <ANIMATE ,CEL-TABLE>
    <QUIT>>
```


### WINPOS
```zil
;  From Shogun
<ROUTINE WINDEF (W TOP LEFT HIGH WIDE)
    <WINPOS .W .TOP .LEFT>
    <WINSIZE .W .HIGH .WIDE>>
```


### WINPUT
```zil
;  From Shogun
<WINPUT 0 ,WCRFUNC
    <COND (.BORD? ,RESET-MARGIN-1)
        (ELSE ,RESET-MARGIN)>>
<COND (<EQUAL? .P ,P-OAR>
    <SET Y <+ .Y 1>>)>
<WINPUT 0 ,WCRCNT .Y>)>)>
```


### WINSIZE
```zil
;  From Arthur
<SET WX <WINGET 0 ,K-W-XSIZE>>
<WINSIZE 0 .WY .WX>
```


### XPUSH
```zil
<GLOBAL MY-STACK <TABLE 1 0 0 0>>
<XPUSH 123 ,MY-STACK>  ;  MY-STACK <TABLE 2 0 123 0>
```


### ZWSTR
```zil
<GLOBAL SRCBUF <TABLE (STRING) "hello">>
<GLOBAL DSTBUF <TABLE 0 0 0>>

<ZWSTR ,SRCBUF 5 1 ,DSTBUF> 
<PRINTB ,DSTBUF>  ;  "hello"
```


## Parser System

### ADD-WORD
```zil
<SETG NEW-PARSER? T>
<COMPILATION-FLAG WORD-FLAGS-IN-TABLE T>
<COMPILATION-FLAG ONE-BYTE-PARTS-OF-SPEECH <>>
<ADD-WORD FOO NOUN <> 12345>
<ADD-WORD BAR PREP>
<SYNONYM BAR BAZ>
```


### ADJ-SYNONYM
```zil
<ADJ-SYNONYM HAPPY JOYFUL>
<ADJ-SYNONYM INTELLIGENT SMART>
<ADJ-SYNONYM BAD AWFUL>
<ADJ-SYNONYM STRONG SOLID>
```


### BIT-SYNONYM
```zil
<BIT-SYNONYM TAKEBIT GETBIT PICKBIT>
<BIT-SYNONYM LIGHTBIT DAYBIT>
```


### BUZZ
```zil
<BUZZ A AN AND ANY ALL EVERY EVERYTHING BUT EXCEPT OF ONE
              THE THEN UNDO OOPS \. \, \">
```


### DIR-SYNONYM
```zil
<DIR-SYNONYM FORE F>
<DIR-SYNONYM AFT A>
<DIR-SYNONYM PORT P>
<DIR-SYNONYM STARBOARD SB>
```


### DIRECTIONS
```zil
<DIRECTIONS NORTH SOUTH EAST WEST NE NW SE SW IN OUT UP DOWN>
```


### PREP-SYNONYM
```zil
<PREP-SYNONYM INTO IN>
<PREP-SYNONYM UPON ON>
<PREP-SYNONYM ACROSS OVER BEYOND>
<PREP-SYNONYM ABOUT REGARDING CONCERNING>
```


### SYNONYM
```zil
<SYNONYM NORTH FORE>
<SYNONYM SOUTH AFT>
<SYNONYM WEST PORT>
<SYNONYM EAST STARBOARD>

<SYNTAX PUT OBJECT = V-INSERT>
<VERB-SYNONYM PUT SLIDE DIP SOAK>
```


### SYNTAX
```zil
<SYNTAX QUIT = V-QUIT>
<SYNTAX CONTEMPLATE OBJECT = V-THINK-ABOUT>
<SYNTAX TAKE OBJECT (FIND TAKEBIT) (MANY ON-GROUND IN-ROOM)
    = V-TAKE>
<SYNTAX PUT OBJECT (MANY TAKE HELD CARRIED) IN OBJECT
    (FIND CONTBIT) = V-PUT-IN PRE-PUT-IN>
<SYNTAX WAKE OBJECT (FIND PERSONBIT) = V-WAKE>

<SYNTAX WAKE UP OBJECT (FIND PERSONBIT) = V-WAKE>
<SYNTAX WAKE OBJECT (FIND PERSONBIT) UP OBJECT
    (FIND KLUDGEBIT) = V-WAKE>
```


### VERB-SYNONYM
```zil
<VERB-SYNONYM SAY TELL>
<VERB-SYNONYM GO MOVE>
<VERB-SYNONYM MAKE CREATE BUILD>
<VERB-SYNONYM GET OBTAIN ACQUIRE>
```


### VOC
```zil
<VERSION XZIP>
<VOC "FALSE" <>>
<VOC "NOUN" NOUN>
<VOC "BUZZ" BUZZ>
<VOC "VERB" VERB>
<VOC "ADJECTIVE" ADJ>
<VOC "PREP" PREP>
  <ROUTINE GO () <TEST-VOC> <INPUT 1>>
  <ROUTINE TEST-VOC ("AUX" P)
    <SET P W?FALSE>
      <TELL "FALSE: Pos=" N <GETB .P 6>
        ", V1=" N <GETB .P 7>
        ", V2=" N <GETB .P 8> CR>
    <SET P W?NOUN>
      <TELL "NOUN: Pos=" N <GETB .P 6>
        ", V1=" N <GETB .P 7>
        ", V2=" N <GETB .P 8> CR>
    <SET P W?BUZZ>
      <TELL "BUZZ: Pos=" N <GETB .P 6>
        ", V1=" N <GETB .P 7>
        ", V2=" N <GETB .P 8> CR>
    <SET P W?VERB>
      <TELL "VERB: Pos=" N <GETB .P 6>
        ", V1=" N <GETB .P 7>
        ", V2=" N <GETB .P 8> CR>
    <SET P W?ADJECTIVE>
      <TELL "ADJECTIVE: Pos=" N <GETB .P 6>
        ", V1=" N <GETB .P 7>
        ", V2=" N <GETB .P 8> CR>
    <SET P W?PREP>
      <TELL "PREP: Pos=" N <GETB .P 6>
        ", V1=" N <GETB .P 7>
        ", V2=" N <GETB .P 8> CR>>

; -->
;  FALSE: Pos=0, V1=0, V2=0
;  NOUN: Pos=128, V1=1, V2=0
;  BUZZ: Pos=4, V1=255, V2=0
;  VERB: Pos=65, V1=255, V2=0
;  ADJECTIVE: Pos=32, V1=0, V2=0
;  PREP: Pos=8, V1=255, V2=0
```


## Object System

### OBJECT
```zil
<OBJECT LAMP
  (IN LIVING-ROOM)
  (SYNONYM LAMP LANTERN LIGHT)
  (ADJECTIVE BRASS)
  (DESC "brass lantern")
  (FLAGS TAKEBIT LIGHTBIT)
  (ACTION LANTERN)
  (FDESC "A battery-powered brass lantern is on the trophy case.")
  (LDESC "There is a brass lantern (battery-powered) here.")
  (SIZE 15)>
```


### PropAdjective
```zil
ADJECTIVE BRASS SMALL
```


### ROOM
```zil
<ROOM INSIDE-HOUSE
    (DESC "Inside House")
    (IN ROOMS)
    (LDESC
"You are standing inside the rotting house. The house is
  sparsely furnished, in fact not at all. On one wall is
  positioned a sign. Beside the sign is a button, and an open
  trap-door is placed on the floor. The exit is west
  and there is a walk-in closet in the eastern wall.")
(UP "You have yet to master the art of flying.")
(EAST TO CLOSET)
(WEST TO OUTSIDE-HOUSE IF FRONT-DOOR-FLAG ELSE ,MSG-025)
(DOWN PER TRAP-DOOR-F)
(ACTION INSIDE-HOUSE-F)
(FLAGS LIGHTBIT NDUNGEONBIT)
(THINGS (<>) (BUTTON) LIGHTBUTTON-F
                 (<>) (SIGN) HOUSE-SIGN-F
                 (<>) (HOUSE FLOOR CLOSET KEYHOLE) STANDARD-F)
(GLOBAL FRONT-DOOR)>
```
