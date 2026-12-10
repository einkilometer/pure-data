# makefilename-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/makefilename-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/makefilename-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/makefilename-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 449 |
| Verbindungen | 274 |
| Verschachtelungstiefe | 3 |
| Canvas-Ebenen | 23 |

## Beschreibung

MULTIPLE SUBSTITUTIONS:
LITERAL %: You can format a string with a literal '%' if you escape it with another '%' (where "%%" becomes "%" , "%%%%" becomes "%%" and so on), f 36
You can connect two or more [makefilename] objects for multiple substitutions. For that , you need to use a literal '%' to set the format string of another [makefilename] object., f 64
<-- and then this number replaces "%d".
<-- this becomes "set dog %d.aif" , for example., f 48
%c - character:
type a character to convert to float, f 19
<--
By the way , you can also perform the opposite conversion (from a character symbol to a float) by using the [list fromsymbol] object., f 48
<-- this is the '@' (at sign) character, f 20
<-- (left curly)
This format specifier allows you to convert from a float (actually integers from 0 to 255) to a character symbol. A symbol input is converted to '0' (and this is also true for any other specifier besides '%s' and '%p')., f 48
%d or %i - signed decimal integer:
Both '%d' and '%i' are the same. This format specifier allows you to insert a signed (negative or positive) decimal integer into a symbol. Note that floats with a decimal point are truncated., f 61
%e or %E - float numbers in scientific notation:
Note that there's a default precision of 6 digits after the decimal point and before 'e'/'E'. You can change this precision as shown later. Also note that trailing zeros (zeros to the right of the decimal point) are always shown. This means you're always aware of the given precision., f 52
This format specifier allows you to insert a float number with scientific notation into a symbol. The '%e' or '%E' pattern specify respectively whether the exponential character is lower (e) or upper (E) case. Also , it prints 'NAN' and 'INF' in all CAPS for %E , while '%e' uses lowercase., f 53
- character
- signed decimal integer
- decimal floating point
%g or %G - floats with or without scientific notation:, f 68
Note that this is the format pattern used by Pd to display numbers in comments , message boxes and also GUI boxes and iemgui's [nbx] (with the same default precision of 6 significant digits)., f 69
Unlike %f' and '%e'/'%E' , this format specifier doesn't show trailing zeros. Therefore , values without significant digits after the decimal point come out looking like integers (as there's not dot at the end). The scientific notation is used in negative form if the exponent value is lower than '-4'. For the positive form , it's used only if the exponent is equal to or higher than the precision value (again this is '6' by default and can be changed later). The '%g' or '%G' pattern specify respectively whether the exponential character is lower (e) or upper (E) case. Also , it prints 'NAN' and 'INF' in all CAPS for %G , while '%g' uses lowercase., f 69
- decimal floating point in scientific notation
%o - unsigned octal:
This format specifier allows you to insert an unsigned (only positive) octal integer into a symbol. Floats are truncated., f 42
- unsigned octal
%s - symbol string:
<-- send it a float
<-- send it a symbol
This format specifier allows you to insert a symbol , but note it also works for float messages. You can set a precision as shown later , but there's no default precision., f 52
- signed decimal integer
%u - unsigned decimal integer:
This format specifier is the same as "%d" or "%i" , but it is unsigned (only positive). Floats are truncated to integers., f 44
%x or %X - unsigned hexadecimal:
This format specifier allows you to insert a signed (only positive) hexadecimal integer into a symbol. Floats are truncated. The '%x' or '%X' specify respectively whether the the characters are lower or upper case., f 51
%p - pointer representation:
This format specifier formats to a platform specific pointer representation of an incoming symbol (floats are cast to int and also converted)., f 53
- pointer representation
For "%x" and "%X" , the number is preceded by "0x" (if %x) or "0X" (if %X)., f 32
For %g and %G , the decimal point and trailing zeroes are not removed. Note that this flag can be combined with '+' or 'space' flags., f 46
The '#' (hash) flag presents an alternate form of some numeric types. For "%o" , the number is preceded by a "0"., f 41
For "%a" and "%A" , the number has a decimal point even if there is no fractional part., f 43
width:
The width field can alternatively take the optional preceding '0' flag , which fills the extra characters with leading zeroes instead of spaces., f 52
You can also combine the width field with the preceding +/space/# flags where pertinent., f 46
The width field takes an integer that sets the number of minimum characters and adds spaces to fill them (justifying the format to the right). This works for all types but the floating point numbers '%f/%F' and '%e'/'%E' ('%g'/'%G' works). An optional '-' flag justifies to the left., f 53
precision:
For symbol srtrings (%s) , the precision sets a maximum character limit. Below , we have a maximum of 4 characters , hence , the symbol "abcde" gets truncated. There's no default precision by the way., f 58
In this case , the width field can be preceded to set a minimum of characters filled with spaces. The example below also makes use of the optional '-' flag to justify it to the left., f 48
For integer types ('%d'/'%i'/'%o'/'%u'/'%x'/'%X') , the precision field does not set a maximum number of characters. Instead , it sets a fixed number of digits and adds zeroes to the left as a fill. This is slightly different than setting a width field with a '0' flag. The difference is only observed for numbers of different signs as below (and without the "+" flag). Note how the width field will suppress a zero to include a minus (-) character., f 64
In the case of '%f' and '%e'/'%E' , the precision field sets the maximum number of digits to the right of the decimal point. The same is actually true for '%a'/'%A' , but it's the number of hexadecimal digits instead. Note that there's a default of 6 digits. Also note that this affects the resolution and can cause the number to be rounded., f 82
For '%g'/%G' , the precision field sets the maximum number of significant digits , not counting leading zeros. Note that there's a default of 6 digits. Also note that this affects the resolution and can cause the number to be rounded. This setting also specifies how it chooses to show the scientific notation when positive , as the exponent value needs to be needs to equal to or higher than the precision number (for negative values , the scientific notation is always chosen if the exponent is less the '-4')., f 87
The precision field behaves differently according to the type (strings , integers of floats). The syntax of this field is specified by a "." and is followed by the precision number. See subpatches below for the examples., f 51
- string
- floats with or without scientific notation
The "+" flag prepends a plus sign for positive signed numeric types (%d/%i/%e/%E/%f/%F/%g/%G). The space (which can be used if escaped by a backslash) uses a space for positive values., f 47
The types can be preceded by optional fields. The sequence syntax is <flags><width><precision><type>. See details below:
(and '-'/'0' flags)
flags*:
The type modifiers (aka length specifiers) are placed before the format specifier and adjust how the data is to be interpreted regarding its size. This is only for integer and float types., f 75
For integer types (%d , %i , %x , %o , '%u'/'%x'/'%X') , the default is 32-bit precision. You can only represent integers correctly with this precision if you're using Pd compiled for 64 bits (aka Pd64). This is because Pd uses 32 bit floats otherwise , which can only represent integers up to 2^24., f 75
For float types (%a/%A , %f , %e/%E and %g/%G) the default is 64-bit precision , but it gets truncated to 32-bit if you're using the single precision version of Pd. Again , you can only truly represent these values in double precision if you're using Pd64., f 75
8-bit unsigned, f 9
16-bit signed
By the way , the range precision for signed integers according to its bits size is -2ˆ(bits-1) to 2ˆ(bits-1) -1 , whereas for unsigned is 0 to 2ˆ(bits) -1 - for example , for 32 bits we have:, f 61
Signed: -2³¹ (-2.147.483.648) to 2³¹ - 1 (2.147.483.647), f 57
The 'h' length modifier is used for integers to specify shorter precisions. You should probably not need this anyway since this is better suited for representing and matching this specifier to a data type and in Pd these can't be shorter than 32-bit. A single 'h' specifies 16-bit precision and 'hh' is 8-bit precision., f 75
On the other hand , the 'l' modifier specifies a higher precision of 64-bit for integers , which Pd can't represent even in Pd64 as the maximum integer is 2^53 in this case., f 75
Unsigned: 0 to -2³² - 1 (4.294.967.295), f 57
The 'L' modifier is for float types and specifies a higher precision than 64-bits , but Pd has a limit of 64-bits in Pd64 and 32 bits in single precision - hence , it's pointless to use it., f 75
type modifiers:
This is a listing of possible printf format types. Open subpatches for more details and examples., f 50
* the apostrophe (') flag is not supported
- floats in hexadecimal
%a/%A - hexadecimal floating-point, f 68
This format specifier allows you to represent a floating point number in hexadecimal form. The '%a' or '%A' specify respectively whether the the characters are lower or upper case. Also , it prints 'NAN' and 'INF' in all CAPS for %A , while '%a' uses lowercase. The number is preceded with "0x" (if %a) or "0X" (if %A). The 'p' character represents the power of 2 exponent (so it separates the fractional hexadecimal part from the exponent in base 2)., f 67
- unsigned integer in hexadecimal
This format specifier allows you to format a float into a symbol without scientific notation. Note that there's a default precision of 6 digits after the decimal point. You can change this precision as shown later. As in 'e'/'E' , trailing zeros are always shown. The '%F' variant just prints 'NAN' and 'INF' in all CAPS , while '%f' uses lowercase.
%f/%F - decimal floating point:
SUBSTITUTING A SYMBOL:
SUBSTITUTING AN INTEGER NUMBER:
- format a "name" with a variable field
symbol - formatted symbol., f 47
1) symbol -
float - input to variable field., f 38
symbol - input to variable field., f 39
set <symbol> - format string with specifiers.
format string with specifiers ('%a' , '%A' , '%c' , '%d' , '%i , %e , %E , %f , %g , %G , %o , %s , %u , %x , %X and %p)., f 54
<= click
<-- numbers replace "%d" in string
<-- "set" message replaces format, f 18
<-- argument is format string, f 15
More details -->
- format a symbol "name" with a variable field
see also:
<-- symbols replace "%s", f 12
<-- number converted to symbol
and string functions in
(Note you can use backslashes to escape and insert a space character in the symbol), f 29
The [makefilename] object generates symbols according to a format string , for use as a series of filenames , table names , or whatnot. You can plug in a variable number or symbol by using different types in the string ("such as %s" , "%c" , "%d" , "%X and others - see subpatch below with all possible types). Each object can have only one variable pattern , but you can cascade objects for multiple substitutions., f 82
updated for Pd version 0.56-0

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

floatatom
├─▶ makefilename dog %d.aif  (inlet 0: Zahl)
│   └─▶ symbolatom #5  (inlet 0: Symbol)
│       └─▶ print Integer  (inlet 0: beliebige Nachricht)
└─▶ makefilename %d  (inlet 0: Zahl)
    └─▶ symbolatom #29  (inlet 0: Symbol)

msg „symbol meat“
└─▶ makefilename dog %s.aif  (inlet 0: Zahl)
    └─▶ symbolatom #7  (inlet 0: Symbol)
        └─▶ print Symbol  (inlet 0: beliebige Nachricht)

msg „symbol hair“
└─▶ makefilename dog %s.aif  (inlet 0: Zahl)

msg „set %d-zebra“
└─▶ makefilename dog %d.aif  (inlet 0: Zahl)

msg „set cat %d.wav“
└─▶ makefilename dog %d.aif  (inlet 0: Zahl)
```

## Objekte

- `5 0 0 0 - - - 0` ×4
- `symbol meat`
- `symbol hair`
- `makefilename` ×2
- `set %d-zebra`
- `14 0 0 0 - - - 0` ×13
- `print Integer`
- `print Symbol`
- `symbol aif`
- `symbol wav`
- `set \$1`
- `4 0 0 0 - - - 0`
- `makefilename not-set-yet`
- `print Multiple`
- `makefilename dog\ %%d.%s`
- `list fromsymbol`
- `7 0 0 0 - - - 0` ×6
- `64`
- `123`
- `makefilename [%c]`
- `10 0 0 0 - - - 0` ×16
- `15 0 0 0 - - - 0` ×2
- `127` ×5
- `-255` ×4
- `1` ×15
- `-1` ×2
- `makefilename [%d]`
- `12.9` ×2
- `-1e+07` ×3
- `makefilename [%i]`
- `2e+09`
- `18 0 0 0 - - - 0` ×22
- `makefilename [%e]` ×2
- `1.23456` ×7
- `2.345e-05` ×9
- `-18` ×6
- `makefilename [%E]`
- `12 0 0 0 - - - 0` ×11
- `1.1e+08` ×3
- `-1800` ×7
- `179` ×4
- `makefilename [%G]` ×2
- `0.999999` ×2
- `makefilename [%g]` ×2
- `0.000123456` ×5
- `8 0 0 0 - - - 0` ×8
- `1.9` ×2
- `9` ×4
- `16` ×4
- `1e+12` ×2
- `1e+09` ×4
- `makefilename [%o]`
- `makefilename [%s]`
- `symbol dog`
- `1e-07`
- `9 0 0 0 - - - 0` ×6
- `makefilename [%u]`
- `makefilename [%x]`
- `255`
- `9.9`
- `makefilename [%X]`
- `makefilename [%p]`
- `0 0 0 0 - - - 0` ×3
- `makefilename [%#o]`
- `makefilename [%#x]`
- `makefilename [%#X]`
- `1e+08`
- `makefilename [%#+g]`
- `17 0 0 0 - - - 0`
- `16 0 0 0 - - - 0`
- `makefilename [%a]` ×3
- `makefilename [%#a]`
- `1.5`
- `-1000` ×2
- `10` ×3
- `symbol abcde` ×3
- `symbol a` ×2
- `symbol abc` ×3
- `-1e+06` ×4
- `31` ×3

_… 58 weitere Objekt-Typen (siehe .pd.txt)_

