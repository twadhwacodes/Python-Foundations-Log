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
## Concept of an object
*Python treats every value or data item , whatever numeric, string, or other type, as an object in the sense that it can be assigned to some variable or can be passed to a function as an argument. Every object in Python is assigned a unique identity(ID) which remains the same for the lifetime of that object.
* The ID is akin to the memory address of the object. The function id() returns the identity of an object.
For Example:-

<img width="1260" height="267" alt="Screenshot 2026-12-21 232640" src="https://github.com/user-attachments/assets/5b94dce6-2609-4f04-8228-a9648be1d94e" />


