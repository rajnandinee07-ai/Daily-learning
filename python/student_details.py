student = str(input("Enter student name: "))
sub1 = input ('enter science marks: ')
sub2 = input('enter maths marks: ')
sub3 = input ('enter english marks: ')
sub4 = input ('enter history marks: ')
sub5 = input ('enter geography marks: ')


total = int(sub1) + int(sub2) + int(sub3) + int(sub4) + int(sub5)
print(f"{student} has scored {total} out of 500")
percentage = (total / 500) * 100
print (f"{student} has scored {percentage}%")

if percentage >= 90:
    print(f"{student} has scored {percentage}% and grade is A+") 
elif percentage >= 80:
    print(f"{student} has scored {percentage}% and grade is A")
elif percentage >= 70:
    print(f"{student} has scored {percentage}% and grade is B")
elif percentage >= 60:
    print(f"{student} has scored {percentage}% and grade is C") 
else:
    print(f"{student} has scored {percentage}% and grade is Fail")    
