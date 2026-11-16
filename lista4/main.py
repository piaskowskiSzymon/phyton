import sys
from lista4_1 import Prime, PrimeNumbers, IsPrime

komenda = sys.argv[1]
liczba = int(sys.argv[2])

if komenda == "pn":
    print(PrimeNumbers(liczba))
elif komenda == "pr":
    print(Prime(liczba))
elif komenda == "ip":
    print("true" if IsPrime(liczba) else "false")
