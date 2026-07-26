num = int(input("Enter a Number: "))
t = num
numLen = 0

while t > 0:
    numLen = numLen + 1
    t = int(t / 10)

if numLen >= 4:
    numLen = int(numLen / 2)
    chk = 0
    while num > 0:
        rem = num % 10
        if chk == numLen:
            midone = rem
        elif chk == (numLen - 1):
            midtwo = rem
        num = int(num / 10)
        chk = chk + 1
    prod = midone*midtwo

    print("The product of the Mid Digits:", prod)

else:
    print("The number you have given is not at least a 4-digit number.")