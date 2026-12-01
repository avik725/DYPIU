def power(x, n):
    if n == 0:
        return 1
    else:
        return x * power(x, n - 1)
x = float(input("Enter the base: "))
n = int(input("Enter the exponent: "))

if n < 0:
    print("Please enter a non-negative exponent.")
else:
    print(x, "^", n, "=", power(x, n))
