import math;

def findZero(f, a, b, eps):
    lo = a
    hi = b
    while hi - lo > eps * 2.0 :
        mid = (lo + hi) / 2.0
        if mid == lo or mid == hi :
            break
        if f(lo) * f(mid) <= 0.0:
            hi = mid
        else :
            lo = mid
    return (lo + hi) / 2.0

def square1(x):
    return (x-1) * (x +2)

def cosinus(x):
    return math.cos(x / 2.0)

def main():
    print("Choose function")
    print("1 - (x-1) * (x +2); 2 - cos(x/2)")
    try:
        choice = int(input("Function: "))
        if choice == 1:
            f = square1
        elif choice == 2:
            f = cosinus
        else:
            print("Error - Bad function!")
            return

        a = float(input("a = "))
        b = float(input("b = "))
        k = int(input("k = "))

    except ValueError:
        print("Error - Bad input!")
        return

    if a >= b:
        print("Error - a must be less than b")
    elif k < 1:
        print("Error - k must be positive")
    elif f(a) * f(b) >= 0.0:
        print("Error - f(a) * f(b) must be negative")
    else:
        eps = 10.0 ** -k
        x = findZero(f, a, b, eps)
        print(f"x = {x:.10f}")

if __name__ == "__main__":
    main()
