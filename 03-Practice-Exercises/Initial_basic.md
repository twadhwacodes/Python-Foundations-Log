# 🐍 PYTHON PRACTICE QUESTIONS 
Here, in this respository, we are gonna do some basic questions of python .

## Question 1 :
**Write a python script to input two numbers and find their sum and product.**


**Answer:-**


```python
num_1=int(input("Enter the first number:- "))
num_2=int(input("Enter the second number:- "))
add = num_1+num_2
product=num_1*num_2
print("The sum of the numbers is :- ", add)
print("The product of the numbers is :-",product)
```

<img width="643" height="160" alt="Screenshot 2026-12-22 004326" src="https://github.com/user-attachments/assets/8371dde0-49f1-445b-aa77-1babf21ba4f6" />

---

## Question 2:
**A student has to travel a distance of 900 km by car at a certain average speed. Write a python script to find the total time taken to cover the distance


**Answer:-**


```python
distance=900
avg_speed=int(input("Enter the average speed of the car:- "))
time_taken=distance/avg_speed

print("The time taken to cover the distance is :-",time_taken,"hr")
```

<img width="1097" height="341" alt="Screenshot 2026-12-22 005205" src="https://github.com/user-attachments/assets/58621197-a1eb-4dfa-aade-b56f7d40b512" />

---

## Question 3:
**Write a python code to calculate simple interest by inputting the value of principal amount, rate and time period from the user.**

**Answers:-**


```python
principal = float(input("Enter the principal amount:- "))
rate=float(input("Enter the annual rate of interest:- "))
time=float(input("Enter the time period:- "))
simple_interest = (principal*rate*time)/100
amount=principal+simple_interest
print("Simple Interest:- ",simple_interest)
print("Amount payable:- ",amount)
```

<img width="666" height="211" alt="Screenshot 2026-12-23 002908" src="https://github.com/user-attachments/assets/7a7fe7c4-b0e2-48f0-b85d-c669eb3a1df7" />


---

## Question 4:
**Write a program to convert the time inputted in minutes into hours and remaining minutes.**

**Answers:-**

```python
time=int(input("Enter the time in minutes:- "))
hours=time//60
minutes=time%60
print("Hours are :- ",hours)
print("Minutes are :-", minutes)
```

<img width="557" height="351" alt="Screenshot 2026-12-23 003752" src="https://github.com/user-attachments/assets/20e6303b-b1a6-41fe-9717-d8dc455ba1a6" />

---

## Question 5:
**Write a program to obtain temperature in Celsius and convert it into Fahrenheit using the formula:  F= C*9/5 +32**

**Answers:-**

```python
celsius= float(input("Enter the temperature in celsius:- "))
print("Temperature in celsius :-",celsius)
fahrenheit = (celsius*9)/5 +32
print("Temperature in fahreheit is:-",fahrenheit)
```

<img width="641" height="114" alt="Screenshot 2026-12-23 004722" src="https://github.com/user-attachments/assets/14b7020e-003a-41b2-8baa-43ed993fb9ad" />

---

## Question 6:
**Write a program to calculate and display the selling price of an item. Cost price and profit is to be accepted by user.**

**Answers:-**

```python
cost_price=int(input("Enter the cost price:- "))
profit=int(input("Enter the profit:- "))
selling_price=cost_price + profit
print("Selling price:- ",selling_price)
```

<img width="436" height="121" alt="Screenshot 2026-12-27 000443" src="https://github.com/user-attachments/assets/54a6d1b6-5997-44ad-bedb-64d6786a38d8" />

---

## Question 7:
**A year is a leap year if it is divisible by 4, except that years divisible by 100 are not leap years unless they are also divisible by 400. Write a program that asks the user for a year and print whether it is a leap year or not.**


**Answers:-**

```python
year=int(input("Enter the year number you wish:-  "))
if year%400 == 0 or year%4 == 0 and year%100 !=0:
    print(year,"is a leap year.")
else:
    print(year,"is not a leap year.")

```

<img width="681" height="73" alt="Screenshot 2026-12-27 001231" src="https://github.com/user-attachments/assets/ccbfe761-fc9c-473b-bc43-eb909ff52c42" />


---


## Question 8:
**Write a python program that accepts cost price and quantity of pencil from the user. Calculate and display total price.**


```python
cost_price=int(input("Enter the cost price of pencil:- "))
quantity=int(input("Enter the quantity:- "))
total_price=cost_price*quantity
print("Total price is:- ",total_price)
```

<img width="581" height="123" alt="Screenshot 2026-12-27 011918" src="https://github.com/user-attachments/assets/a18a135a-60db-4855-90ca-23a939575212" />


---

## Question 9:
**Write a program that asks the user to enter their name and age. Print a message addressed to the user that tells the user the year in which they will turn 100 years old.**

```python
name=input("Enter your name:- ").capitalize()
age=int(input("Enter your age:- "))
year=2026+ (100-age)
print(name,":You will turn 100 in",year)
```

<img width="531" height="107" alt="Screenshot 2026-12-27 012443" src="https://github.com/user-attachments/assets/f50936c6-5db5-4032-9938-612deed7dd84" />

---

## Question 10:
**Write a program to swap two numbers using a third variable.**

```python
a=int(input("Enter the first number:- "))
b=int(input("Enter the first number:- "))
print("-"*75)
print("Before Swapping Values:- ")
print("Value of first variable a is:- ",a)
print("Value of second variable b is:- ",b)
print("-"*75)
c=a
a=b
b=c
print("After Swapping Values:- ")
print("Value of first variable a is:- ",a)
print("Value of second variable b is:- ",b)
print("-"*75)
```

<img width="665" height="417" alt="Screenshot 2026-12-27 020746" src="https://github.com/user-attachments/assets/98a339ee-8588-445f-985a-195ea9c42c33" />

---

## Question 11:
***Write a program to swap two numbers without using a third variable.**
```python
a=int(input("Enter the first number:- "))
b=int(input("Enter the first number:- "))
print("-"*75)
print("Before Swapping Values:- ")
print("Value of first variable a is:- ",a)
print("Value of second variable b is:- ",b)
print("-"*75)
a,b=b,a
print("After Swapping Values:- ")
print("Value of first variable a is:- ",a)
print("Value of second variable b is:- ",b)
print("-"*75)
```

<img width="665" height="417" alt="Screenshot 2026-12-27 020746" src="https://github.com/user-attachments/assets/98a339ee-8588-445f-985a-195ea9c42c33" />


---
