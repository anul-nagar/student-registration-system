import sys

students_data = {}

logged_user = ''
logged = False

def register():
    global students_data
    print("\n--- Student Registration ---")
    username = input("Enter a username: ")

    if username in students_data:
        print("Username already exists. Please try a different one.")
        main()
        return

    password = input("Enter a password: ")
    name = input("Enter your full name: ")
    student_id = input("Enter your Student ID/Enrollment No.: ")
    branch = input("Enter your Branch (e.g., CSE, ME, ECE): ")
    year = input("Enter your current year of study: ")
    email = input("Enter your email address: ")
    phone = input("Enter your phone number: ")
    dob = input("Enter your Date of Birth (DD-MM-YYYY): ")
    address = input("Enter your current address: ")
    guardian_name = input("Enter your guardian's name: ")

    students_data[username] = {
        'password': password,
        'name': name,
        'student_id': student_id,
        'branch': branch,
        'year': year,
        'email': email,
        'phone': phone,
        'dob': dob,
        'address': address,
        'guardian_name': guardian_name,
    }
    print(f"\nRegistration successful for {name}!")
    main()

def login():
    global logged_user, logged
    print("\n--- Student Login ---")

    if logged:
        print(f"You are already logged in as {logged_user}.")
        main()
        return

    username = input("Enter your username: ")
    password = input("Enter your password: ")

    user = students_data.get(username)

    if user and user['password'] == password:
        logged = True
        logged_user = username
        print(f"\nWelcome back, {user['name']}! You are now logged in.")
    else:
        print("Invalid username or password.")
    main()

def show_profile():
    print("\n--- Your Profile ---")
    if not logged:
        print("You are not logged in. Please log in to see your profile.")
    else:
        profile = students_data[logged_user]
        print(f"Username:        {logged_user}")
        print(f"Full Name:       {profile['name']}")
        print(f"Student ID:      {profile['student_id']}")
        print(f"Branch:          {profile['branch']}")
        print(f"Year:            {profile['year']}")
        print(f"Email:           {profile['email']}")
        print(f"Phone Number:    {profile['phone']}")
        print(f"Date of Birth:   {profile['dob']}")
        print(f"Address:         {profile['address']}")
        print(f"Guardian's Name: {profile['guardian_name']}")
    main()

def update_profile():
    global students_data
    print("\n--- Update Profile ---")
    if not logged:
        print("You are not logged in. Please log in to update your profile.")
        main()
        return

    profile = students_data[logged_user]
    print("Select the detail you want to update:")
    print(f"1. Full Name (current: {profile['name']})")
    print(f"2. Email (current: {profile['email']})")
    print(f"3. Phone Number (current: {profile['phone']})")
    print(f"4. Address (current: {profile['address']})")
    print("5. Password")
    print("6. Back to Main Menu")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        profile['name'] = input("Enter new full name: ")
        print("Name updated successfully!")
    elif choice == '2':
        profile['email'] = input("Enter new email: ")
        print("Email updated successfully!")
    elif choice == '3':
        profile['phone'] = input("Enter new phone number: ")
        print("Phone number updated successfully!")
    elif choice == '4':
        profile['address'] = input("Enter new address: ")
        print("Address updated successfully!")
    elif choice == '5':
        profile['password'] = input("Enter new password: ")
        print("Password updated successfully!")
    elif choice == '6':
        pass
    else:
        print("Invalid choice.")
    main()

def logout():
    global logged_user, logged
    print("\n--- Logout ---")
    if not logged:
        print("You are not logged in.")
    else:
        print(f"Goodbye, {students_data[logged_user]['name']}! You have been logged out.")
        logged_user = ''
        logged = False
    main()

def terminate():
    print("\nThank you for using the Student System. Exiting now.")
    sys.exit()

def main():
    print("\n============================")
    print("Welcome to Student System")
    print("============================")
    response = input('''
        Choose an option:
        1. Registration
        2. Login
        3. View Profile
        4. Update Profile
        5. Logout
        6. Exit

            Select option 1/2/3/4/5/6: ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        terminate()
    else:
        print("\nInvalid Choice. Please select a correct option.")
        main()

if __name__ == "__main__":
    main()

