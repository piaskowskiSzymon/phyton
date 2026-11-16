import math

def PrimeNumbers(n):
    count = 0
    i = 2
    while i <= n:
        if IsPrime(i):
            count += 1
        i += 1
    return count

def IsPrime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i <= n // i:
        if n % i == 0:
            return False
        i += 2
    return True

def Prime(n):
    def Sieve(s, rozmiar):
        for _ in range(rozmiar + 1):
            s.append(True)
        s[0] = False
        s[1] = False
    def ComputeSieve(s):
        for i in range(2, len(s)):
            if s[i]:
                j = i * i
                while j < len(s):
                    s[j] = False
                    j += i
    def NPrime(s, n):
        licznik = 0
        for i in range(len(s)):
            if s[i]:
                licznik += 1
                if licznik == n:
                    return i
    if n < 6:
        granica = 15
    else:
        granica = int(n * (math.log(n) + math.log(math.log(n)))) + 1
    s = []
    Sieve(s, granica)
    ComputeSieve(s)
    return NPrime(s, n)