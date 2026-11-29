num= int(input("enter the number: "))
print ("The number is: ", num)
if num ==0:
    print ("Type=Zero")
elif num >0:
    print ("Type=Positive")
else:
    print ("Type=Negative")


if num %5 ==0 and num%3 ==0:
    print ("Divisible by 5 and 3")
else:
    print ("Not divisible by 5 and 3")


if num %2==0:
    print ("Parity=Even")
else:
    print ("Parity=Odd")

