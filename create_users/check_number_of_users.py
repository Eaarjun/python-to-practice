# Take input from users on how many employees are there and print it on the screen

""" For this question first I will take input from the users on how many employee details they want to create

     I will use a for loop to iterate through number of employees

     I will define a function which takes the input and prints the details 

     I will store the details in a list and print the list 

     After this, I will ask the user if they want to check how many employees they have entered
    
 """
employee_details_list = []

num_employees = int(input("Enter the number of employees: "))

for i in range(num_employees):
      def employee_details():
    # Take input from the user
        name = input("Enter employee name: ")
        age = input("Enter employee age: ")
        department = input("Enter employee department: ")
        position = input("Enter employee position: ")
        
        # storing details in a dictionary
        employee_dict = {
            "Name":name,
            "Age":age,
            "Department":department,
            "Position":position
        }

        employee_details_list.append(employee_dict)
    
    # Call the function
      employee_details()

check_number_of_employees = input("Do you want to check how many employees you have entered? (yes/no): ")

if check_number_of_employees.lower() =="yes":
    print(f"Total number of employees: {num_employees}")
else:
    print("Thank you!")