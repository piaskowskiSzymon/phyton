def Totient(n):
    if n == 0:
        return 0
    wynik = n
    m = n

    p = 2
    while(p * p <= m):
        if m % p == 0:
            wynik = wynik // p * (p-1)
            while(m % p == 0 ):
                m //= p
        p += 1

    if m > 1:
        wynik = wynik // m * (m-1)
    return wynik