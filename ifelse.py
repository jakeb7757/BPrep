import math
import os
import random
import re
import sys

n = 22

if n % 2 != 0:
    print('Weird')
elif n % 2 == 0 & n >= 2 & n < 6:
    print('Not Weird')
elif n % 2 == 0 & n > 5 & n < 21:
    print('Weird')
elif n % 2 == 0 & n > 20:
    print('Not Weird')
else:
    print('This isn\'t being caught by a case')

w = 22
if w % 2 == 0 & w > 22:
    print(w)
    if w > 20:
        print(w)
