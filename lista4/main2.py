import sys
from lista4_2 import Totient

for arg in sys.argv[1:]:
    n = int(arg)
    print(Totient(n))