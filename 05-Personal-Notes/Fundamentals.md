# INTRODUCTION

>[!NOTE]
> A Python program, sometimes called a script, is a sequence of definitions and commands.

>[!NOTE]
> **Python Syntax** refers to a set of rules that defines how users and the system should write and interpret a python program
>
>In order to write and run your program in python , we must be familiar with its syntax . Syntax are nothing but rules ; Like grammatical rules in English language , Python syntax is rules in Python programming rules .
>
>Unlike C++, declaration of variables is not required in Python and memory management is automatically done by Python.
Whatever value we assign to the variable, the data type of the variable will be same as the data type of value. Hence, it is said that Python supports dynamic typing

>[!TIP]
> **PR [Point to Remember]:-** Data types are inbuilt in Python and, hence, Python supports dynamic typing
>
>**Dynamic Typing:-** Dynamic typing is a programming language feature where variable types are checked and determined at runtime—based on the value currently stored—rather than declared and checked beforehand
>
>Before going deep, first let's discuss basic elements of Python, viz. character set, token, expression ,statement, operators and input-output,etc.
>

## 📘 PYTHON CHARACTER SET

Character set is a set of valid characters recognized by Python. It represents any letter, digit or any symbols on the keyboard . Python uses traditional ASCII character set. However, the latest version recognizes the Unicode character set:
* **Letters:** A-Z,a-z
* **Digits:** 0-9
* **Specific Symbols:** + - / * ** \ () [] {} // % = != == < > . "" '' , : ; ! # @ & _ - ^ ?
*  **Whitespaces:** Blank space, tabs('\t'), carriage return('\r'), newline, formfeed
*  **Other Character:** All other 256 ASCII and Unicodecharacters

## 📘 TOKENS

A Token is the smallest element of a **Python script** that is meaningful to the interpreter. Each component of a programming statement is referred to as a **token**.
The following categories of tokens exist:-
* identifiers
* keywords
* literals
* operators
* puncuators
 
**Keywords:** The reserved words of python, which have a special fixed meaning for the interpreter, are called Keywords.
>[!TIP]
>No keyword can be used as an identifier

**Identifiers:** The  name of an variable, constant, function or module is called an identifier.
* Some of the rules for defining identifiers are :-
* First character of an identifier should start with a character or an undercover(_) but not with a digit.
* No special characters are allowed except underscore(_).
* Reserve words cannot be used as an identifier.
* Space is not allowed.
* Upper and lower case are treated differently.

>[!NOTE]
>The most commonly used identifier is a variable which is a named memory location that contains a value. The value of a variable can be exchanged depending upon the execution of the program.

* **Examples of valid identifier:** abc,x12y,india_3e1,name,etc.
* **Examples of invalid identifier:** 12digit,ed@ge, happy place, Roll no., etc.

**Literals(constants):** A fixed numeric or non-numeric value is called a literal. It can be defined as a number, text or other data that represents values to be stored in variables.They are also knowns as constants. 
* Python supports the following types of literals:-
* String literals- for example, a="abcd",n="Nepo", etc.
* Numeric (integer) literal- for example, p=2, f_v=583, etc.
* Floating literal- for example, d=43.09 , v_i=1.3 , etc.
* Boolean literal- for example, value=True , value_2 = False, etc.
* Collection literal- for example, list1=[1,2,5,1,5,2,7], tuple1=(1,8,2,5,3,6,9), etc.
* None literal- A special literal that indicates the absence of a value or an undefined value.

**Operators:** A symbol or a word that performs some kind of operation on given values and returns the result. Examples of operators are: +, - / ,*, etc.

**Punctuators/Delimiters:** These are the symbols which can be used as separators of values or to enclose some values. Examples of delimiters are: () {} [] : , ;

>[!NOTE]
> '#' symbol is used to insert comments is not considered as a token. That's why any comment itself is not a token.
>
## 📘 Concept of an object
* Python treats every value or data item , whatever numeric, string, or other type, as an object in the sense that it can be assigned to some variable or can be passed to a function as an argument. Every object in Python is assigned a unique identity(ID) which remains the same for the lifetime of that object.
* The ID is akin to the memory address of the object. The function id() returns the identity of an object.
For Example:-

<img width="1260" height="267" alt="Screenshot 2026-12-21 232640" src="https://github.com/user-attachments/assets/5b94dce6-2609-4f04-8228-a9648be1d94e" />

## Variables And Data Types
* A variable is like a container that stores values that you can access or change. Variable as the name suggests, has been derived from the word "vary" which means that a variable may vary during the execution of the program .
* Variable provide a way to associate names with objects.

Let's take an example:- 

<img width="857" height="358" alt="Github 20_12_26 @2" src="https://github.com/user-attachments/assets/8192d379-c29d-44ea-af11-67554509cdf0" />

Let's understand this code line by line :
* x start with the value  30 and y starts with 40.
* in line 3, a variable z is created and equals y-x , which is 10.
* Next, x is changed to the current value of z , which is 10
* Finally, y is changed to current value of x, which is 10
* And the value of z remains as it is
* So, in the end x, y, z all are 10 .

Thus, a variable may vary during the execution of the program

>[!NOTE]
>print() statement is used to display the value assigned to a variable. The print statement can print multiple values on a single line.
>The comma(,) separates the list of values and variables that are printed
>Backslash n(\n) is an escape sequence , it is used to print the following output to next line


* A variable has three main components:-
* A) Identity of the variable
* B) Type of the Variable
* C) Value of the Variable

# A) Identity of the variable
* It refers to the object's (here, variable) address in the memory which does not change once it has been created.

<img width="245" height="84" alt="Screenshot 2026-12-21 235955" src="https://github.com/user-attachments/assets/ce5a7ac9-11c8-409a-9827-7060d31a0763" />


# B) Type (Data Type ) of the Variable:
* In Python , each value is an object and has a data type associated with it.
* Data type refers to the value it has and the allowable oprations on those value.

<img width="343" height="259" alt="Screenshot 2026-12-22 000657" src="https://github.com/user-attachments/assets/a156a62a-f72a-4e6b-81ba-9f3a97af79e1" />

**Number:**
* Number data type stores numeric values.
* Long integers do not form a separate group of instructions but are included in integer or 'int'.

a) **int(integer):** Integers represent whole numbers without any fractional part. They can be positive or negative and have unlimited size in Python.
>[!Note]
>An integer can be of any length.

<img width="757" height="465" alt="Screenshot 2026-12-22 001915" src="https://github.com/user-attachments/assets/76bedd9e-f715-4e34-833d-a1fab2dac578" />

* Examples of integers recognized by python are: 6,-43,4445656,-56565431649842231657922010000116443316,etc.
* While writing a large integer value , do not use commas to separate digits.Also, integers should not have leading zeroes.
>[!Note]
>Range of an integer in Python has unlimited range, subject to available memory.

b) **float(floating point number):** Floating point numbers denote real numbers or floating point values(i.e., numbers with fractional part).Floating point numbers are written with a decimal point that separates the integer from the fractional numbers.
>[!Note]
>The fractional part of a floating point number can also be 0 (zero).

* Examples of floating point numbers are: 52.23.20.3036,-62.78, etc.
>[!Note]
>A value stored as a floating point number in python can have a maximum of 53 bits of precision.

c) **complex numbers:** Complex numbers in python are made up of pairs of real and imaginary numbers. They take the form 'x + yJ' or 'x + yj' , where 'x' is a float and the real part of the complex number. On the other side is yJ, where 'y' is a float and J, or its lowercase indicates the square root of an imaginary number -1. This makes 'y' the imaginary part of the complex number.

<img width="416" height="434" alt="Screenshot 2026-12-28 234411" src="https://github.com/user-attachments/assets/d3ab6857-31eb-494b-a965-a6cc7620a438" />


* Examples of complex numbers are : 6+3J, 5-7J , -1-9J ,etc
>[!Note]
>Complex numbers are not extensively used in python programming

**Bool (Boolean):**
* Boolean data type is a sub-type of integer. It represents one of the two possible values-True or False. Any expression which can be True or False has the data type bool.

>[!Note]
>A Boolean True value is non-zero, nuo-null and non-empty.

>[!Caution]
>Remember:- The Boolean argument should always have T(capital letter) for True and F(capital letter) for False.
 

* Examples of Boolean are:-


<img width="331" height="236" alt="Screenshot 2026-12-28 234607" src="https://github.com/user-attachments/assets/ab75320f-c1e4-4703-8aab-7786e97e80bb" />

**Sequence:**
* A sequence is a group of items with a well-defined ordering where each item is indexed by an integer. The three sequence data types available in python are strings, lists and tuples.

a)**String:** A string is a sequence of characters that can be a combination of letters, numbers and special symbols, enclosed within quotation marks, single or double or triple (' ' or " " or "' "'). These quotes are not part of the string. They only define the starting and ending of the string. A string may have any character, sign or even space in between them.

* For examples:-

<img width="411" height="236" alt="Screenshot 2026-12-29 000002" src="https://github.com/user-attachments/assets/6f7aaa5d-8bfa-4ecf-b20a-26f69b67ee0a" />


>[!Note]
>String literals in python are defined by enclosing text in either type of quotes- single quotes or double quotes. Multiline strings can be represented by using even triple quotes.


b) **List:** List is a sequence of items separated by commas and the items are enclosed in square brackets[].
* For examples:-

* <img width="708" height="127" alt="Screenshot 2026-12-29 001759" src="https://github.com/user-attachments/assets/c334a278-abc6-4ab4-835c-d4a2f4edb127" />
 
c) **Tuple:** Tuple is a sequence of items separated by commas and items are enclosed in parenthesis(). This is unlike list, where values are enclosed in square brackets[]. Once created , cannot change the tuple.

* For examples:-

<img width="544" height="121" alt="Screenshot 2026-12-29 001902" src="https://github.com/user-attachments/assets/0975849d-3ab5-4508-9a7e-988a0be0ebf9" />

> [!NOTE]
> **Escape Sequence:-** Python allows you to represent a string containing non-graphic characters (characters that cannot be directly typed from the keyboard, such as backspace, tab space, or carriage return) using escape sequences. An escape sequence is written as a backslash (`\`) followed by one or more characters.
>
> Remember: the backslash (`\`) is interpreted as an escape marker rather than a literal character unless escaped (`\\`) or using a raw string (`r"..."`).

| Escape Sequence | Meaning | Example |
| :--- | :--- | :--- |
| `\\` | Backslash | `"C:\\path"` or `r"C:\path"` |
| `\'` | Single quote | `'It\'s'` |
| `\"` | Double quote | `"Say \"hi\""` |
| `\n` | Newline (line feed) | `"Line 1\nLine 2"` |
| `\r` | Carriage return | `"abc\rXY"` |
| `\t` | Horizontal tab | `"Col1\tCol2"` |
| `\b` | Backspace | `"abc\b"` |
| `\f` | Form feed | `"Page1\fPage2"` |
| `\a` | ASCII bell (alert) | `"\a"` |
| `\v` | Vertical tab | `"A\vB"` |
| `\0` | Null character | `"\0"` |
| `\ooo` | Octal value (1–3 digits) | `"\101"` (`'A'`) |
| `\xhh` | Hex value (2 hex digits) | `"\x41"` (`'A'`) |
| `\uhhhh` | 16-bit Unicode character | `"\u0041"` (`'A'`) |
| `\Uhhhhhhhh` | 32-bit Unicode character | `"\U0001F600"` (`'😀'`) |
| `\N{name}` | Unicode character by name | `"\N{COPYRIGHT SIGN}"` (`'©'`) |




**Mapping:**
* A mapping object maps immutable values to arbitrary objects.
* This data type is ordered and mutable.
* There is currently only one standard mapping type, the dictionary.

 * **Dictionary:-** Dictionary in python holds data item in key value pairs. Items in a dictionary are enclosed in curly brackets {}. Dictionaries permit faster access to data. Every key is separated from its value using a colon(:) sign. The key-value pair can be accessed using the key. The keys can be of any immutable data type and their values of any data type .

* For example:-

<img width="768" height="198" alt="Screenshot 2026-12-31 001106" src="https://github.com/user-attachments/assets/dab2e38e-b221-44ac-9b68-0f69556e378f" />

**None:**
* This is a special data type with a single value. It is used to signify the absence of value/condition evaluating to false in a situation. It is represented by None. Python doesn't display anything when we give the command to display the value of a variable containing value as None. On the other hand, None will be displayed by printing the value of the variable containing None using print() statement.

>[!Caution]
>Remember:- The first character in None should always be capital


*For example:- 


<img width="305" height="314" alt="Screenshot 2026-12-31 001826" src="https://github.com/user-attachments/assets/9c944355-48e2-460c-a0dd-aefdd797587a" />

>[!Tip]
>**Usage of Python Data Types:**
>It is preferred to use lists when we need a simple iterable collection of data that may be frequently modified.
>Tuples are used when we do not need any change in the data.
>If our data is being constantly modified or we need a fast lookup based on a custom key or we need a logical association between the key-value pair, it is preferred to use dictionaries.

**Type():**
* If we need to know the type of a variable, *i.e.*, what type of values does it hold /point to, then type() function can be used.


* For example:- 

<img width="355" height="705" alt="Screenshot 2026-12-31 003712" src="https://github.com/user-attachments/assets/bf0f99ed-b885-4602-af72-1d0a3edef8f8" />
  
<img width="648" height="243" alt="Screenshot 2026-12-31 003730" src="https://github.com/user-attachments/assets/5a111909-6d38-4f50-9913-8fc543ecf74a" />


# Value of the Variable/Object:
* Variables provide a means to name values so that they can be used and manipulated later. To bind value to a variable, we use assignment operator(=) . This process is called as building of a variable.

**The assignment operator(=)**
* Values are assigned to variable using assignment operator(=).

* For example:-

<img width="356" height="121" alt="Screenshot 2026-12-31 004857" src="https://github.com/user-attachments/assets/158082bb-c6e3-4bd8-a799-b0b918244d62" />


**Concept of L-value and R-value:**
The L-value represents an object that occupies some identifiable address in memory.

The variable which is at the left-hand side of an assignment operator is called the Left value or the L-value. There can be any valid expression on the right-hand side of the assignment operator. The expression which is at the right-hand side of an assignment operator is called the Right value or R-value.

## Multiple Assignments

In python we can declare multiple variables in a single statement .It is used to enhance the readability of the program.
Multiple assignments can be done in following two ways:- 
* **Assigning multiple values to multiple variables:**

      var1,var2,var3,...varN=value1,value2,value3,....,valueN
* This statement will declare  variables var1,var2,var3,...,varN with value1,value2,value3,....valueN respectively.
   
* **Assigning same value to multiple variables:**
  
      var1=var2=var3=...=varN= value1
* This statement will declare variables var1,var2,var3,...,varN, all with value1.


## Variable Names

There are certain rules in python which have to be followed to form valid variable names. Any variable that violates these rules will be an invalid variable name.
The rules to be followed are:- 
* A variable must start with an alphabet or an underscore character. No other.
* A variable cannot contain spaces.
* A variable name can contain any number of letters, digits and underscore(_). No other character apart from these are allowed.
* A python keyword cannot be used as a variable name.
* Variable names are case-sensitive, *i.e.*, name and NAME are two different variables.
* A variable should always give an indication of what they are used for.

## Mutable and Immutable Data Types

* Variables, whose value can be changed after they are created and assigned, are called **mutable variables.**
* Variables, whose value cannot be changed after they are created and assigned, are called **immutable variables.** When an attempt is made to update the value of an immutable variable, the old variable is destroyed and a new variable is created by the same name in memory.

* **Examples of mutable objects:-** list, dictionary, set, etc.
* **Examples of immutable objects:-** int, float, complex, bool, string, tuple, etc.

 Python handles mutable and immutable objects differently. Immutable objects are quicker to access than mutable objects. Also, immutable objects are fundamentally expensive to "change" because doing so involves creating a copy. Changing mutable objects is cheap.
 
>[!Tip]
>Once an immutable objects loses its binding to its variable, the Python interpreter may delete the object and release the allocated memory to be used for other tasks. This process of automatic memory management is called Garbage Collection.


## Keywords 
Keywords are different from variable names. Keywords are reserved words used in Python interpreter to recognize the structure of a program.
For checking the list of keywords do this:-


<img width="1352" height="266" alt="Screenshot 2027-01-02 005754" src="https://github.com/user-attachments/assets/001df9de-3609-4df4-82ef-c35ec05f0c4a" />



>[!Tip]
>All the keywords are in small alphabets except for False, True and None, which start with capital alphabets.


