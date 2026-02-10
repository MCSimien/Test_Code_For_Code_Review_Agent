
def primeFactors(inputNumber):
    factors = []
    divisor = 2
    while inputNumber != 1:
        if (inputNumber % divisor) == 0:
            factors.append(divisor)
            inputNumber = inputNumber/divisor
        elif divisor > inputNumber:
            break
        else:
            divisor += 1
    print(factors)

primeFactors(630)
primeFactors(13)
primeFactors(60)


def isPalindrome(inputString: str):
    a= inputString.lower()
    a = a.replace(' ','')
    a = a.replace('\'','')
    a = a.replace('-','')
    print(a)
    a = a.replace('\\s','')
    print(a)

    if (a[::1] == a[::-1]):
        return True
    else:
        return False
    
import re
def isPalindrome2(inputString: int):
    inputClean = ''.join(re.findall(r'[a-z]+', inputString.lower()))
    backwards = inputClean[::-1]
    return inputClean == backwards

def doTheMath2(input:int)->None:
    print(f'Multiply {input * 2}')
    print(f'Divide {input / 2}')
    print(f'Power {input ** 2}')

