print ("Welcome to Python ATM")

bb = 10000
print ("Account Balance: ",bb)

withro = int(input("Enter withdrawal amount: "))

if withro <0:
    print ("invalid amount")
elif withro >bb:
    print ("insufficient balance")
else:
    print ("Withdrawal Successful")

Withdrawal = bb-withro
print ("withdrawal amount: ",withro)



remain= bb-withro
print ("remainig amount: ",remain)