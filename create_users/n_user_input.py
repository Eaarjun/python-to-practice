#  Take input of 5 users and print the data back

# Ask the user how many users they want to input

num_users = int(input("Enter the number of users"))

for i in range(num_users):
    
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
