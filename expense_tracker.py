#import turtle to draw bar chart

import turtle

# Add Expense
def add_expense():
    try:
        with open('expenses.txt', 'r') as file:
            content = file.read()
        if not content.strip():  #If the file is empty, add header
            with open('expenses.txt', 'w') as file:
                file.write("Date\tAmount\tCategory\tDescription\n")
    except FileNotFoundError:
        #If there is no file for expenses then create a new file
        with open('expenses.txt', 'w') as file:
            file.write("Date\tAmount\tCategory\tDescription\n")
    except Exception as e:
        print(f"Error initializing the file: {e}")

        # user inputs a date
    while True:
        try:
            date = input("Please enter the date (YYYY-MM-DD): ")
            # Date format control
            date_parts = date.split("-")
            if len(date_parts) != 3:
                raise ValueError("The format is invalid: Please enter the date as YYYY-MM-DD.")
            year, month, day = date_parts
            # Convert year, month, and day to integers
            year = int(year)
            month = int(month)
            day = int(day)

            # Check if year is valid
            if year<2023 or year >2050:#If we consider the current year,year must be over 2023
                #To avoid enormous numbers, year must be under 2050
                raise ValueError("Please enter a valid year")

            # Check if month is valid
            if month < 1 or month > 12:
                raise ValueError("The month must be between 1 and 12. Please enter a valid month.")

            # Check if day is valid
            if day < 1 or day > 31:
                raise ValueError("The day must be between 1 and 31. Please enter a valid day.")
            break#exit from 'while True' loop
        except Exception as e:
            print(f"Error adding expense: {e}")

    #user inputs an amount
    #infinite loop until the user enters a valid amount
    while True:
        try:
            amount = float(input("Please enter the amount: "))
            # Check if amount is valid
            if amount <= 0:
                raise ValueError("The amount must be greater than zero.")
            break
        except Exception as e:
            print(f"Error adding expense. Please enter a valid amount: {e}")


     #user selects a category
    #infinite loop until the user selects a valid category
    while True:
        try:
            categories = ["Food", "Housing", "Transportation", "Education", "Entertainment", "Shopping", "Other"]
            category_choice = int(input("Please choose a category (1 to 7):\n"
                                         "1. Food\n"
                                         "2. Housing\n"
                                         "3. Transportation\n"
                                         "4. Education\n"
                                         "5. Entertainment\n"
                                         "6. Shopping\n"
                                         "7. Other\n"))
            # Check if category is valid
            if category_choice < 1 or category_choice > 7:
                raise ValueError("Invalid choice. Please choose a number between 1 and 7.")
            category = categories[category_choice - 1]
            break
        except Exception as e:
            print(f"Error adding expense. Please enter a valid category: {e}")

    #user inputs a description
    while True:
        try:
            description = input("Please enter the description: ")
            if not description.strip():  # Check if description is empty
                raise ValueError("Description cannot be empty.")
            break
        except Exception as e:
            print(f"Error adding expense. Please enter a valid description: {e}")

    # Write to file
    try:
        with open('expenses.txt', 'a') as file:
            file.write(f'{date}\t{amount}\t{category}\t{description}\n')
        print("Expense added successfully!")
    except Exception as e:
        print(f"Error saving expense: {e}")


#View Expenses

#Display All Expenses
def all_expenses():
    try:
        with open("expenses.txt","r")as file:
            print("\nAll expenses as a list:")
            #reads expenses line by line and splits it by '\t'
            for line in file:
                expense=line.strip().split("\t")
                print(f"{expense}")#displays expenses as a list
    except FileNotFoundError:
        print("The file 'expenses.txt' does not exist. Please add some expenses first.")
    except Exception as e:
        print(f"Error viewing all expenses: {e}")

#Display expenses grouped by category

def view_expenses_by_category():
    expenses=[] #We create an empty list to use later
    dict_of_categories={"Food":[],"Housing":[],"Transportation":[],
                        "Education":[],"Entertainment":[],"Shopping":[],"Other":[]}
    #First,read the expenses.txt
    try:
       with open("expenses.txt","r")as lines:
        next(lines)#we pass the first line because its header
        for line in lines:
            expense=line.strip().split('\t')#seperate words with'\t'
            expenses.append(expense)#we read the file and convert it to a list of expenses
    except FileNotFoundError:
      print("The file expenses.txt doesn't exist.Please add some expenses.")
      return#If there's an error function will stop

    #Group expenses by category
    for expense in expenses:
        category=expense[2].strip()#take category from third column
        if category not in dict_of_categories:
            category="Other"#if category doesn't exist in dict_of_categories,write expenses on category "Other"
        dict_of_categories[category].append(expense)#add expenses to its category

    #print expenses by category
    print("Expenses Grouped by Category:")
    for category,expenses_items in dict_of_categories.items():
        print(f"\nCategory: {category}")
        for expense_item in expenses_items:
            print('\t'.join(expense_item))#Print expenses separated by tabs


#Draw bar chart
def draw_bar_chart():

    ####Reads data from expenses.txt, calculates total expenses per category,
    ####and draws a bar chart using the turtle module

    try:
        # Read expenses from the file
        with open('expenses.txt', 'r') as file:
            lines = file.readlines()

        # Initialize total expenses for each category
        total = {
            "Food": 0,
            "Housing": 0,
            "Transportation": 0,
            "Education": 0,
            "Entertainment": 0,
            "Shopping": 0,
            "Other": 0 }

        # Process each line of the file (skip header)
        for line in lines[1:]:
            parts = line.strip().split('\t')  # Split line into parts
            if len(parts) >= 3:  # Ensure valid data
                category = parts[2]
                amount = float(parts[1])

                # Add the amount to the category
                if category in total:
                    total[category] += amount

                #Actually it's not necessary for this application .But if we add an expense to expense.txt file directly
                #it can be useful
                else:
                    total["Other"] += amount

        # Prepare data for the bar chart
        heights = list(total.values())
        categories = list(total.keys())
        max_height = max(heights)
        num_bars = len(categories)
        border = 10

        # Set up the turtle screen
        wn = turtle.Screen()
        wn.setworldcoordinates(0 - border, 0 - border, 40 * num_bars + border, max_height + border)
        wn.bgcolor("blue")

        # Set up the turtle
        alex = turtle.Turtle()
        alex.color("yellow")
        alex.fillcolor("red")
        alex.pensize(3)

        # Draw the bars
        for i, height in enumerate(heights):
            alex.begin_fill()
            alex.left(90)
            alex.forward(height)
            alex.write(f"{categories[i]}: {height}", align="center")
            alex.right(90)
            alex.forward(40)
            alex.right(90)
            alex.forward(height)
            alex.left(90)
            alex.end_fill()

        wn.exitonclick()

    except FileNotFoundError:
        print("Error: The file 'expenses.txt' does not exist. Please create the file and try again.")
    except Exception as e:
        print(f"An error occurred: {e}")


#Filtering
def filter_search():
        try:
            print("1 .Filter by category")
            print("2 .Search from description")

            #user inputs the filtering choice
            choice=input("Please choose what you want for filtering(1-2):")

            #filtering by category
            if choice=="1":
                filtering_category=input("Please enter a category")
                filtering("category",filtering_category)

            #filtering by description
            if choice=="2":
                filtering_description=input("Please enter the word to search from description")
                filtering("description",filtering_description)
            choice=int(choice)
            if choice>2 or choice<1:
                raise ValueError("Your choice must be 1 or 2")
        except Exception as e:
            print(f"Error filtering. Please try again: {e}")


#it is created for filter_search() function
def filtering(filter_by,filter_value):
    with open("expenses.txt","r")as f:
        lines=f.readlines()
        print(lines[0])#to print header
        for line in lines[1:]:
            data=line.split('\t')
            #check if filter value exist in file and print the line
            if filter_by=="category" and filter_value.lower()==data[2].lower():
                print(line.strip())
            elif filter_by=="description" and filter_value.lower() in data[3].lower():
                print(line.strip())


# Main menu
def main_menu():
    #infinite loop
    while True:
        try:
            print("\nPersonal Expense Tracker")
            print("1. Add Expenses")
            print("2. View Expenses")
            print("3. Produce Bar Chart for Expenses")
            print("4. Search/Filter")
            print("5. Exit")

            #get the users choice
            choice = input("Please enter your choice (1-5): ")

            #according to  the user's choice call a function
            if choice == "1":
                add_expense()
            elif choice == "2":
                print("\na. Display All Expenses")
                print("b. Grouped by Category")
                choice_2 = input("Please enter your choice: ")
                if choice_2 == "a":
                    all_expenses()
                elif choice_2 == "b":
                    view_expenses_by_category()
                else:
                    print("Your choice is not valid.")
            elif choice == "3":
                draw_bar_chart()
            elif choice=="4":
                filter_search()
            elif choice == "5":
                print("Exiting the application. GOODBYE!")
                break#exiting from loop
            else:
                print("Invalid choice. Please try again.")
        except Exception as e:
            print(f"Error in main menu: {e}")

# Run the Program
if __name__ == "__main__":
    main_menu()


