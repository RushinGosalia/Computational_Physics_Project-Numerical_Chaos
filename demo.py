n = int(input("Enter number of iterations (n): "))
r = float(input("Enter the value of r: "))
x = float(input("Enter the initial value of x: "))

def first_n(x_init, r, n):
    values = [0]*(n+1)
    values[0] = x_init
    x = x_init

    for i in range(1, n+1):
        x = r * x * (1 - x)
        values[i] = x

    return values

if x < 0 or x > 1:
    print("Invalid input: 0<x<1.")
elif r < 0 or r > 4:
    print("Invalid input: 0<r<4.")
else:
    result = first_n(x, r, n)
    print("All values:", result)