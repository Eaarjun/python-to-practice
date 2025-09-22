# Write a program that take input from the user about the employee details and prints the data back

def employee_details():
    # Take input from the user
    name = input("Enter employee name: ")
    age = input("Enter employee age: ")
    department = input("Enter employee department: ")
    position = input("Enter employee position: ")
    
    # Print the employee details
    print("\nEmployee Details:")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Department: {department}")
    print(f"Position: {position}")

# Calling the function

employee_details()

