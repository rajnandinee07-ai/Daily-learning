current_age= int(input("Enter your age: "))
#when you will turn 100
if current_age < 100:
    years_left = 100 - current_age
    print(f"You will turn 100 in {years_left} years.")
else:
    print("You are already 100 or older.")

