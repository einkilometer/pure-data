# expr-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/expr-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/expr-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/expr-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 934 |
| Verbindungen | 440 |
| Verschachtelungstiefe | 3 |
| Canvas-Ebenen | 38 |

## Beschreibung

For instance:
A symbol inlet - defined as '$s#' (# being the inlet number) - is used to receive the array names., f 55
[expr] can set values to an array index with "=" (a.k.a. "store function") as in:, f 41
Note that variables '$f#' are also possible as the array index , but it won't make sense since there's no interpolation and float inputs are just truncated to integers., f 55
<-- index to read from the array, f 33
[expr] , [expr~] and [fexpr~] can read values from arrays (without interpolation). The syntax is arrayname[index].
Even though you can also use arrays in [expr~] and [fexpr~]. They cannot write values to arrays and the index values cannot be audio variables (just either '$i#' or '$f#')., f 39
Basic examples:
Further details:, f 8
A simpler practice that will always work for both table names and variables is to just have '\$0' after a symbol character , such as:, f 41
On the other hand , the '-' character is used for the subtraction operator. Thus , '\$0-x' is interpreted as "ID number" minus 'x' in the [expr] object below and not as the array name to the right., f 27
This does load the object even though "\$0-x" doesn't correspond to the array name. But see how the Pd window gives an error that it can't find the 'x' table when trying to produce an output., f 26
A solution for such array name issues is to send the table name as a symbol input. But this doesn't deal with variable names as they can't be loaded as symbols!, f 43
error
(works)
But it is important to note the restrictions of adopting the C-style expression syntax , where symbols cannot start with a number , so '\$0x' or '\$0_x' are illegal as Pd turns '\$0' into a number and thus the object won't load giving a syntax error!, f 62
try now -->
<-- try
'\$0' - the patch ID number used to force locality in Pd - may be used in the definition local array names in [expr] , [expr~] or [fexpr~]. You can also use it to set local variable names in value objects that are retrieved in [expr] , [expr~] and [fexpr~]. This is especially useful in abstractions., f 62
Note however that you can use the var() function to load a string that uses \$0 in any way you desire., f 39
see also:
Add
Multiply
Divide
Subtract
Bitwise And
Bitshift Right
Bitshift Left
Bitwise Exclusive Or
Bitwise Or
Bitwise Not
(one's complement)
if(condition , true , false)
<= clips at -10 and 10
Syntax: if(condition , true , false)
You can also nest an if function as a true/false expression:, f 32
It accepts expressions as true/false as well:
random values from 10 to 19
random values from -100 to 100
The random function generates random numbers within a given range , specified by the two arguments. The range is from the first argument to the second argument minus one., f 51
Unlike other pseudo number generators in Pd , you cannot set a seed value., f 49
see also:
Sums a range of indexes, f 8
Sums all indexes, f 8
Gives array size, f 5
avg - Averages all indexes
Avg - averages a range of indexes
There are 5 functions that operate on arrays: Avg , avg , Sum , sum and size., f 45
You can use a symbol type to specify the array name via the inlet. Up to [expr] version 0.57 symbol types had to be put in double quotes (as in "$s1"). In [expr] versions 0.58 and up this has been deprecated and is no longer the case. It still works but a warning is given for you to remove the quotes., f 32
exp - 1
error function
complementary error function, f 14
Raise to the power of
Square root
Cube root
Exp: 'e' raised to the power of, f 15
Factorial
Natural log
Natural log of input + 1
Log base 10
Multiply by integral power of 2, f 20
Error functions
second argument
sine
cosine
tangent
arc sine
arc cosine
arc tangent
inverse hyperbolic sine, f 10
inverse hyperbolic cosine, f 10
inverse hyperbolic tangent, f 10
hyperbolic tangent, f 10
hyperbolic cosine, f 10
hyperbolic sine, f 10
All trigonometric functions expect the input in radians (except the arc or inverse ones)., f 89
euclidean distance function
arc tangent of 2 coordinates
amplitude
phase
The example to the right implements a cartesian to polar function. The hypot function gives the euclidean distance from two coordinate points (x , y). The 'atan2' function takes a coordinate pair (y-vertical / x-horizontal) and gives you an angle in radians between -pi and pi., f 38
imaginary (y)
real (x)
The store function is defined with "=" , and it can store the result of any operation into a variable or table index.
These are organized in different groups. Click on the subpatches below to check each group:
Logical Not
Logical And
Logical Or
Less than
Greater than
Greater than
or equal
or equal
Less than
Equal
Not Equal
turn a float into a symbol, f 13
A string in quotes is output as a symbol., f 21
turn upper case to lower case
concatenate strings
abbreviation
functions to compare strings, f 15
Get span until character in string, f 19
return string from found character, f 18
String Functions: for more info see the HTML reference (or C language manuals), f 79
turn lower case to upper case
string length
(type)
checking for null symbol input
First bang the [expr] , then click one of the below , then bang [expr] again, f 34
null symbol
define arrays of different sizes
Get the size of an array by setting the name with a message and concatenating with the "\$0" symbol. If no symbol is given , defaults to "expr0_\$0"., f 27
Here's a bit more complicated example, f 20
symbol() takes up to 3 arguments , see details below, f 21
symboln(flt , decimal length)
No arguments will give you a null symbol , a single argument is useful to turn a float into a symbol as seen in the parent example. For floats , a second argument sets the decimal length. This is like setting 'n' in the %.nf syntax of sprintf()., f 66
see also:
For ints and symbols , 2 arguments is like setting 'n' in %.nd and %.ns respectively., f 51
3 arguments produces a symbol from string/symbol , int , float , according to the %m.ns , %m.nd , %m.nf syntax in sprintf()
Note that functions that output symbols only work in [expr]
convert to int
convert to float
maximum / minimum
"is infinite" and "is finite", f 15
"is Nan" (not a number), f 8
truncate a float
ceil / floor
get signed integer, f 10
get signed fractional, f 11
absolute value
round floats to integers, f 12
(integer)
(float)
remainder functions
convert to integers
copy the sign of the right input number, f 20
(float)
The 'var' function takes a symbol and interprets it as a variable name., f 37
See also:
MTDI x Hertz
Acoustic conversions
dB x RMS
dB x Power
Here are all the operators and functions available for [expr] , [expr~] and [fexpr~]. The functions that output a symbol string are only possible with [expr]. All other functions work for the three objects , even though the given examples are only presented with [expr]., f 53
A bang evaluates the expression, f 17
example of trigonometric functions
Integer numbers inside the [expr] object are interpreted as integers , not floats. Hence , the result of the division below to the left is also an integer and it's the same if you have an '$i#' variable , but '$f#' works fine.
NOTE About integers and integer variable types:
'$f1' is a float from the 1st inlet , '$i2' is an integer from the second inlet (so float input values are truncated to integers).
See how '()' is used to force an operation priority for the sum. Otherwise '*' and '/' have priority., f 33
Note that a bang also evaluates the expression with the previously set values., f 34
A semicolon can be used to create and separate different expressions (up to 100). If so , an outlet is created for each expression and they're evaluated from right to left (or bottom to up) order:, f 30
Pd turns "8.0" into "8" and [expr] will see it as an integer. One way to deal with this is with the "float" function to convert an integer to a float. A possible workaround is to have just a decimal point and the number inside parenthesis. Pd sees this as a symbol and doesn't remove the dot and [expr] will see it as a float. Other hacks like that are possible , see below:, f 61
a list input spreads values into inlets (as is common in Pd)., f 33
Here are some basic examples of the [expr] object. This object only takes the variables: "$f#" , "$i#" and "$s#"., f 63
'8.' becomes a float -->
also becomes a float -->
Symbol strings are also supported in [expr] , which can also output symbols. You can define a symbol string if it's inside quotes., f 75
<---------
If not inside quotes , symbols will be either treated as variable names (defined in [value] objects) or as array names (if you use index values inside brackets , more info on both cases in [pd [value] and [pd Arrays] in the parent patch). There are also functions for manipulating strings (see [pd All_functions] in the parent as well)., f 75
frequency
amplitude
Move the slider to change the limiter threshold (from 0-1)., f 29
A simple limiter/clip example:
Examples:
NOTE: The vector/block size can be set with the [block~] or [switch~] objects , and is 64 samples by default., f 49
see also:
a semicolon also creates more expressions and outlets (up to 100), f 24
make sure to turn on the audio for the [expr~] examples ----->, f 31
DSP on/off
Besides '$f#' , '$i#' and '$s#' , [expr~] takes '$v#' variables. Note that the first inlet of [expr~] needs to be of type '$v1'. The reasoning is that you must at least one signal input to justify using [expr~] , so let it be the first one. You can still send floats to this left inlet as floats sent to audio inlets are promoted to signals., f 64
- $x1: same as $x1[0] , $x2: same as $x2[0] (and so on)., f 60
- $x: same as $x1[0]., f 60
- $y: same as $y1[-1]., f 60
- $y1: same as $y1[-1] , $y2: same as $y2[-1] (and so on)., f 60
clears output buffer
increment value
set last output value ($y1[-1])
- clear: clears all the previous input and output buffers, f 60
- clear x#: clears the previous values of the #th input, f 60
- clear y#: clears the previous values of the #th output, f 60
- set y# <list>: sets the as many supplied values of the #th output (e.g. "set y3 1 2" sets $y3[-1] = 1 and $y3[-2] = 2).
Simple FIR filter:, f 58
change values to filter the frequencies, f 23
- set <list>: sets the first past values of each output (e.g. "set 0.1 2.2 0.4" sets y1[-1] = 0.1 , y2[-1] = 2.2 , and y3[-1] = 0.4).
- set x# <list>: sets as many supplied values of the #th input (e.g. "set x2 1 2" sets $x2[0] = 1 and $x2[-1] = 2)., f 60
Simple accumulator example:
[fexpr~] responds to the following methods:, f 63
more examples:
-10 offset filters audio at frequency of 2205 Hz -20 offset filters audio at frequency of 1102.5 Hz, f 50
NOTE: - [fexpr~] operates on sample level data for things like filter design and can be very cpu intensive!, f 69
There are shorthands as follows:
- stop: stops the computation of [fexpr~], f 60
- start: starts the computation of [fexpr~], f 60
As noted , [fexpr~] can be CPU expensive! By default , [fexpr~] is on when it is loaded , but you can save CPU and control when it is on or off with the 'start' and 'stop' messages. Below , you need to click 'start' to get it running., f 73
fractional sample index offset, f 17
When fractional index offset is used for either input or output samples (with '$f#' or '$x#' variables) , [fexpr~] determines the value by linear interpolation., f 63
In the following example , you can continuously change the sample input index from 0 to -10 (the point that filters the frequency of 2205 Hz)., f 63
$y1 -> $y1[-1] $y2 -> $y2[-1] $y3 -> $y3[-1], f 15
-20
20
-20
20
0
40
Lorenz Equations written with 3 state variables X , Y , and Z:, f 30
dX/dt = pr * (Y - X)
dY/dt = X(r - Z) - Y
dZ/dt = X*Y - bZ, f 20
hear a click and audio stops , the system went unstable and you need to bang on the top again to reload the default values., f 46
This is an example of how [fexpr~] can be used to solve differential equations such as the lorenz equations. Semicolons create new outlets as usual (up to 100). Here we have 3 expressions , so we now have '$y2' and '$y3' variables., f 49
<00 Note the shorthands:
<-- sets initial values of $y1[-1] , $y2[-1] , and $y3[-1]
<-- experiment with these parameter values. If you
bang to start -->, f 9
'n' index for '$x#' is from 0 to minus "vector size - 1"., f 58
Besides '$f#' , '$i#' and '$s#' , [fexpr~] takes '$x#' and '$y#' variables (and no '$v#' variables from [expr~]). Note that the first inlet of [fexpr~] needs to be of type '$x1' (cannot be '$f1' , '$i1' or '$s1'). You can still send floats to this left inlet as floats sent to audio inlets are promoted to signals. The '$x#' and '$y#' types are input and output samples defined by 'n':, f 71
The vector (or 'block') size is defined by the [block~] or [switch~] objects. The default is 64 so it's from 0 to -63 for '$x#' and -1 to -63 for $y#. As such , $x#[0] specifies the current sample input , and $y#[-1] the last sample output., f 72
DSP on/off
'n' index for '$y#' is from -1 to minus "vector size - 1".
(click on the subpatches to open them), f 13
First inlet is a float input that adds to an array value whose index is defined by an integer input from the second inlet and the third inlet takes a symbol for the array name., f 50
- evaluation of audio signal expressions
- evaluation of audio signal expressions
- evaluation of control data expressions
on a vector by vector basis, f 38
on a sample by sample basis, f 38
this window opens the html reference link via the [pdcontrol] object., f 25
<= click
(arguments set 'n' number of inlets and type)
symbol - if inlet type is '$s#' or '$i#'., f 44
(number of expressions define 'n' numbers of outlets)
1) list -
float - (for [expr] only) expression result., f 58
signal - (for [expr~] and [fexpr~] only) expression result.
- expression evaluation family of objects.
signal -
if inlet type is '$v#' ([expr~]) or '$x#' ([fexpr~]) , leftmost inlet is always signal in [expr~]/[fexpr~].
clear <symbol> -
bang - in [expr]: evaluate expression., f 64
set <list> - in [fexpr~]: set values for previous input/output values., f 70
stop/start - in [fexpr~]: stop/start computation., f 70
in [fexpr~]: clear input/output memory , optional symbol specifies a specific input (such as x1) or output (y1)., f 57
float - if inlet type is '$f#' or '$i#' ('#' is inlet number)., f 62
symbol - (for [expr] only) expression result., f 59
expression including operators , functions , inlet types , float and symbols. See html reference and examples for all operators and functions. Semicolons create more expressions (and outlets). Inlet type has the format '$t#' - where 't' is type (f , i , s , v and x) and # is the inlet number , [fexpr~]'s 'x' and 'y' types also have a sample number inside brackets (default: output zeros)., f 66
'n' index for '$x#' is from 0 to minus "vector size - 1".
<-- Open HTML reference
- acoustic conversions
- other binary operators (control only), f 40
- trigonometric functions (control only)
Expression evaluation family of objects By Shahrokh Yadegari - Version 0.58, f 75
Updated for Pd version 0.55-1
All you have to do is just use the variable name into the expression:, f 27
[expr] , [expr~] and [fexpr~] can access variables set into [value] objects., f 34
It is also possible to assign values to variables inside the expr family of objects with "=" (a.k.a the "store function")., f 38
loading values into [value] objects ------->, f 16
Expressions are output from right to left order in [expr] , since they're evaluated from bottom to top. This means you need to update a variable and call it in the above expression , check it ------------->, f 51
The 'var' function takes a symbol and interprets it as a variable name., f 19
You can technically assign variable values in [expr~] , but this doesn't really make sense as it deals with whole signal vectors and not single values. As for [fexpr~] , this can be useful as it operates on a sample by sample basis , note however that they're evaluated from top to bottom instead. This means you need to update a variable and call it in the below expression , check the following example:, f 75
- unary/binary operators
'n' index for '$y#' is from -1 to minus "vector size - 1".
These objects have several built in operators and functions and the syntax is quite similar to how expressions are written in C. Pd also has many math objects that could be used instead (and they can run faster) , but [expr] and can be conveniently used for complex expressions and has some functions that are not present in other Vanilla objects. The [expr] object receive input variables via the inlets and understand the variable types: '$f#' (floats) , '$i#' (integers) and '$s#' (symbols) - '#' is the inlet number (up to 100) as below:, f 98
[expr~] also accepts the same types but has an exclusive input variable defined as '$v#' - which stands for an audio signal 'vector' (or block) and the 1st inlet needs to be of this type., f 80
<-- Audio signal vector/block
[fexpr~] is like [expr~] but has exclusive variable types defined as: '$x#[n]' (an input audio sample from inlet # indexed by 'n') and '$y#[n]' (an output audio sample from outlet # indexed by 'n')., f 91

## Ablauf

> **Wie das zu lesen ist:** jede Zeile ist eine Verbindung im Patch —
> links das sendende Objekt, rechts das empfangende. `(inlet N: …)` nennt den
> Eingang, an dem die Verbindung landet, und was er bedeutet. Die Einrückung
> zeigt, was das angesprochene Objekt daraufhin weiterreicht; ein Objekt kann
> mehrere Ausgänge haben, deshalb entstehen Bäume.
>
> Pd setzt bei mehreren Eingängen zuerst den **rechten** und löst mit dem
> **linken** die Ausgabe aus („heiß“/„kalt“) — diese Reihenfolge ist Teil der
> Funktion eines Patches, nicht bloß eine Zeichenreihenfolge.

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

symbolatom
└─▶ expr $f1 + $s3[$i2]  (inlet 2)

floatatom #16
└─▶ expr $f1 + $s3[$i2]  (inlet 1: variabler Eingang 2)

floatatom #17
└─▶ expr $f1 + $s3[$i2]  (inlet 0: variabler Eingang 1)

sig~ 1
└─▶ expr~ $v1 + $f2  (inlet 0: Signal 1)

floatatom #23
└─▶ expr~ $v1 + $f2  (inlet 1: Signal 2)

bng
└─▶ Unterpatch #35  (inlet 0: je nach Inhalt)
```

## Objekte

- `4 0 9 0 - - - 0`
- `10 0 0 0 - - - 0` ×28
- `expr $s2[$f1]` ×2
- `5 0 9 0 - - - 0`
- `9 0 0 0 - - - 0` ×10
- `loadbang` ×9
- `8 0 100 0 - - - 0`
- `symbol array100`
- `expr array100[$i1]`
- `expr array100[1] = $f1`
- `expr~ $v1 + array100[1]`
- `fexpr~ $x1 + array100[1]`
- `vsl 19 162 0 10 0 0 empty empty empty 0 -9 0 12 #dfdfdf #000000 #000000 0 1`
- `cnv 19 218 128 empty empty empty 20 12 0 12 #ffffff #404040 0`
- `cnv 19 218 128 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`
- `symbol \$0-x`
- `5 0 99 0 - - - 0` ×2
- `5 0 0 0 - - - 0` ×136
- `expr \$0-x[$f1]`
- `value x\$0`
- `value y_\$0`
- `expr x\$0 \; y_\$0`
- `1.3`
- `4.7`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×19
- `cnv 19 198 148 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`
- `v \$0-y`
- `expr var("\$0-y")`
- `block~`
- `value`
- `expr $f1 + 4`
- `expr $f1 * 4`
- `expr $f1 - 1`
- `expr $f1 / 10`
- `expr ~ $f1`
- `expr $f1 & 3`
- `expr $f1 << 1`
- `expr $f1 >> 2`
- `expr $f1 ^ 1`
- `expr $f1 | 3`
- `expr if($f1 > 0 \, $f1 * 10 \, $f1 - 1)`
- `expr if($f1 > 10 \, 10 \, if($f1 < -10 \, -10 \, $f1))`
- `expr if($f1 >= 0 \, 1 \, -1)`
- `expr random(10 \, 20)`
- `expr random(-100 \, 101)`
- `random` ×2
- `noise~`
- `array random`
- `0 0 0 0 - - - 0` ×14
- `8 0 0 0 - - - 0` ×10
- `4 0 0 0 - - - 0` ×9
- `expr Sum("table" \, 3 \, 9) \; sum("table") \; size("table")`
- `symbol table`
- `expr avg("table") \; sum("table") / size("table")`
- `expr Avg("table" \, 3 \, 9) \; Sum("table" \, 3 \, 9) / 7`
- `cnv 19 198 138 empty empty empty 20 12 0 12 #e0e0e0 #404040 0` ×8
- `expr size($s1) \;`
- `expr pow($f1 \, 2)`
- `expr ln($f1) \; log($f1)`
- `expr fact($f1)`
- `3` ×4
- `expr log1p($f1)`
- `expr log10($f1)`
- `expr ldexp($f1 \, 3)`
- `expr exp($f1) \; expm1($f1)`
- `expr sqrt($f1)`
- `expr cbrt($f1)`
- `expr erf($f1) \; erfc($f1)`
- `expr sin($f1)`
- `expr cos($f1)`
- `expr tan($f1)`
- `expr asin($f1)`
- `expr acos($f1)`
- `expr atan($f1)`
- `expr asinh($f1)`
- `expr acosh($f1)`
- `expr atanh($f1)`
- `expr sinh($f1)`
- `expr cosh($f1)`
- `expr tanh($f1)`

_… 219 weitere Objekt-Typen (siehe .pd.txt)_

