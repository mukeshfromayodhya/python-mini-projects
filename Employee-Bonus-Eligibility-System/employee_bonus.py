# user details input
emp_name = input("Enter employee name: ")
salary = int(input("Enter employee's salary: "))
exp = float(input("Enter employee's experience: "))
performance = float(input("Enter employee's performance rating: "))
# logic
if salary < 50000:
    if exp >= 2:
        if performance >= 4:
            print(f"{emp_name} is eligible for performance bonus.")
        else:
            print(f"{emp_name} is not eligible due to his performance rating is under 4.")
    else:
        print(f"{emp_name} is not eligible due to his experience is under 2 years.")
else:
    print(f"{emp_name} is not eligible due to his salary more than 50000rs.")

