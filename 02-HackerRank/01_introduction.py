# --- 1. Say "Hello, World!" With Python ---
# Task: Print "Hello, World!" to stdout.
print("Hello, World!")


# --- 2. Python If-Else ---
# Task: Print "Weird" if n is odd or even in [6, 20]; otherwise print "Not Weird".
n = int(input().strip())
if n % 2 != 0 or (6 <= n <= 20):
    print("Weird")
else:
    print("Not Weird")
