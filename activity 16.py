'''import random
Otp=random.randint(1000,9999)
print('otp sent: ',Otp)
user_value=int(input('Enter otp : '))
if user_value==Otp:
    print('otp matched')
else:
    print('otp not matched')'''


import random

user=input('choose any 1: rock,paper or scissors:  ').lower()
options=['rock','paper','scissor']
computer=random.choice(options)

if user=='rock':
    if computer=='scissor':
        print('you win')
    else:
        print('you lose,paper covers rock')
elif user=='paper':
    if computer=='rock':
        print('you win')
    else:
        print('you lose,scissor cuts paper')
elif user=='scissor':
    if computer=='paper':
        print('you win')
    else:
        print('you lose,rock breaks scissor')
else:
    print('invalid choice ... pls enter rock,paper or scissor')

import math
print(math.sin(45))
print(math.cos(60))
print(math.tan(60))
 
print(math.ceil(45.490))
print(math.floor(45.460))
print(math.factorial(5))



