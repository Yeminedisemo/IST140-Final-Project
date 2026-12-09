# Function to add a guest
def add_guest(event_data):  # Defines a function that receives the event_data dictionary.

    print("\n----- Add Guest -----")  # Prints the heading for the Add Guest section. \n creates a new line.

    # Existing guests, used to block duplicate names
    guests = event_data.get("guests", [])  # Gets the guest list from event_data. If it doesn't exist, returns an empty list.

    # Get guest name
    while True:  # Repeats the loop until a valid guest name is entered.
        name = input("Enter guest name: ").strip()  # Gets the guest's name and removes extra spaces from the beginning and end.

        if name == "":  # Checks whether the user entered an empty name.
            print("Guest name cannot be empty.")  # Displays an error message if the name is empty.

        elif any(g["name"].lower() == name.lower() for g in guests):  # Checks whether the name already exists in the guest list. any() checks if at least one guest matches. lower() ignores capitalization differences.
            print("A guest with that name already exists. Please use a different name (for example, add a last initial).")  # Tells the user that duplicate names are not allowed.

        else:  # Runs if the name is not empty and is not a duplicate.
            break  # Exits the while loop because a valid name was entered.

    # Get guest contact information
    contact = input("Enter phone number or email: ").strip()  # Asks for the guest's contact information and removes extra spaces.

    # Create a dictionary for the guest
    guest = {  # Creates a dictionary to store the new guest's information.
        "name": name,  # Stores the guest's name using the name variable.
        "contact": contact,  # Stores the guest's phone number or email.
        "status": "pending",  # Sets the guest's initial RSVP status to pending.
        "attendance": ""  # Leaves attendance empty because it has not been recorded yet.
    }

    # Create the guest list if it does not exist
    if "guests" not in event_data:  # Checks whether the guests key exists in the event_data dictionary.
        event_data["guests"] = []  # Creates an empty guest list if one does not already exist.

    # Add the guest to the list
    event_data["guests"].append(guest)  # Adds the new guest dictionary to the end of the guest list.

    print("\nGuest added successfully!")  # Displays a confirmation message that the guest was added.


# Function to display the guest list
def display_guests(event_data):  # Defines a function that receives the event_data dictionary to access guest information.

    print("\n----- Guest List -----")  # Prints the heading for the Guest List section.

    guests = event_data.get("guests", [])  # Gets the guest list from event_data or returns an empty list if it doesn't exist.

    if len(guests) == 0:  # Checks whether the guest list contains zero guests. len() counts the items in the list.
        print("No guests have been added.")  # Displays a message if the guest list is empty.
        return  # Exits the function because there are no guests to display.

    for number, guest in enumerate(guests, start=1):  # Loops through each guest. enumerate() provides a number for each guest, starting at 1.

        print("\nGuest", number)  # Displays the guest's number in the list.

        print("Name:", guest["name"])  # Retrieves and displays the guest's name from the dictionary.
        print("Contact:", guest["contact"])  # Retrieves and displays the guest's contact information.
        print("Status:", guest["status"])  # Retrieves and displays the guest's RSVP status.

        if guest["attendance"] != "":  # Checks whether attendance information has been entered.
            print("Attendance:", guest["attendance"])  # Displays the guest's attendance if the value is not empty.


# Function to update a guest's status
def update_guest_status(event_data):  # Defines a function that allows the user to change a guest's RSVP status.

    print("\n----- Update Guest Status -----")  # Prints the heading for the Update Guest Status section.

    guests = event_data.get("guests", [])  # Retrieves the guest list from event_data.

    name = input("Enter the guest name: ").strip()  # Asks the user which guest they want to update and removes extra spaces.

    for guest in guests:  # Loops through each guest in the guest list to find a matching name.

        if guest["name"].lower() == name.lower():  # Compares the entered name with the guest's name without considering capitalization.

            print("\n1. Confirmed")  # Displays the first RSVP status option.
            print("2. Declined")  # Displays the second RSVP status option.
            print("3. Pending")  # Displays the third RSVP status option.

            choice = input("Select the new status (1-3): ").strip()  # Gets the user's selection and removes extra spaces.

            if choice == "1":  # Checks whether the user selected option 1.
                guest["status"] = "confirmed"  # Changes the guest's RSVP status to confirmed.
            elif choice == "2":  # Checks whether the user selected option 2.
                guest["status"] = "declined"  # Changes the guest's RSVP status to declined.
            elif choice == "3":  # Checks whether the user selected option 3.
                guest["status"] = "pending"  # Changes the guest's RSVP status to pending.
            else:  # Runs if the user enters something other than 1, 2, or 3.
                print("Invalid choice.")  # Displays an error message for an invalid selection.
                return  # Exits the function without updating the guest's status.

            print("\nGuest status updated successfully!")  # Confirms that the guest's RSVP status was changed.
            return  # Exits the function because the matching guest was successfully updated.

    print("Guest not found.")  # Displays this message if the loop finishes without finding the guest.


# Function to remove a guest
def remove_guest(event_data):  # Defines a function that allows the user to remove a guest from the list.

    print("\n----- Remove Guest -----")  # Prints the heading for the Remove Guest section.

    guests = event_data.get("guests", [])  # Retrieves the guest list from event_data.

    name = input("Enter the guest name to remove: ").strip()  # Asks the user for the guest's name and removes extra spaces.

    for guest in guests:  # Loops through each guest in the list to find the requested guest.

        if guest["name"].lower() == name.lower():  # Checks whether the entered name matches the guest's name, ignoring capitalization.

            guests.remove(guest)  # Removes the matching guest dictionary from the guest list.

            print("\nGuest removed successfully!")  # Displays a confirmation message that the guest was removed.
            return  # Exits the function after successfully removing the guest.

    print("Guest not found.")  # Displays an error message if no matching guest was found.


# Function to display guest statistics
def display_guest_statistics(event_data):  # Defines a function that calculates and displays guest RSVP statistics.

    print("\n----- Guest Statistics -----")  # Prints the heading for the Guest Statistics section.

    guests = event_data.get("guests", [])  # Retrieves the guest list from event_data.

    confirmed = 0  # Creates a counter for confirmed guests and starts it at zero.
    pending = 0  # Creates a counter for pending guests and starts it at zero.
    declined = 0  # Creates a counter for declined guests and starts it at zero.

    for guest in guests:  # Loops through each guest in the guest list.

        status = guest["status"].lower()  # Gets the guest's RSVP status and converts it to lowercase.

        if status == "confirmed":  # Checks whether the guest's status is confirmed.
            confirmed += 1  # Increases the confirmed counter by one.
        elif status == "pending":  # Checks whether the guest's status is pending.
            pending += 1  # Increases the pending counter by one.
        elif status == "declined":  # Checks whether the guest's status is declined.
            declined += 1  # Increases the declined counter by one.

    print("Total Guests:", len(guests))  # Displays the total number of guests in the list.
    print("Confirmed:", confirmed)  # Displays the number of confirmed guests.
    print("Pending:", pending)  # Displays the number of pending guests.
    print("Not Attending:", declined)  # Displays the number of guests who declined the invitation.


# Function to track actual guest attendance
def update_guest_attendance(event_data):  # Defines a function that records whether a guest actually attended the event.

    print("\n----- Update Guest Attendance -----")  # Prints the heading for the Update Guest Attendance section.

    guests = event_data.get("guests", [])  # Retrieves the guest list from event_data.

    name = input("Enter the guest name: ").strip()  # Asks the user which guest's attendance they want to update.

    for guest in guests:  # Loops through each guest to find the matching name.

        if guest["name"].lower() == name.lower():  # Compares the entered name with the guest's name without considering capitalization.

            print("\n1. Attended")  # Displays the first attendance option.
            print("2. Absent")  # Displays the second attendance option.

            choice = input("Select attendance (1-2): ").strip()  # Gets the user's attendance selection and removes extra spaces.

            if choice == "1":  # Checks whether the user selected option 1.
                guest["attendance"] = "attended"  # Updates the guest's attendance to attended.
            elif choice == "2":  # Checks whether the user selected option 2.
                guest["attendance"] = "absent"  # Updates the guest's attendance to absent.
            else:  # Runs if the user enters an option other than 1 or 2.
                print("Invalid choice.")  # Displays an error message for an invalid selection.
                return  # Exits the function without changing the attendance.

            print("\nGuest attendance updated successfully!")  # Confirms that the guest's attendance was updated.
            return  # Exits the function after successfully updating attendance.

    print("Guest not found.")  # Displays an error message if no matching guest was found.


# Main function called by main.py
def manage_guests(event_data):  # Defines the main guest management function and receives the event information.

    while True:  # Keeps displaying the guest management menu until the user chooses to leave.

        print("\n========== GUEST MANAGEMENT ==========")  # Displays the guest management menu heading.
        print("1. Add Guest")  # Displays option 1 for adding a guest.
        print("2. Display Guest List")  # Displays option 2 for viewing all guests.
        print("3. Update Guest Status")  # Displays option 3 for changing a guest's RSVP status.
        print("4. Remove Guest")  # Displays option 4 for removing a guest.
        print("5. Display Guest Statistics")  # Displays option 5 for viewing RSVP statistics.
        print("6. Update Guest Attendance")  # Displays option 6 for recording actual attendance.
        print("7. Return to Main Menu")  # Displays option 7 for leaving guest management.

        choice = input("\nEnter your choice (1-7): ").strip()  # Asks the user to select a menu option and removes extra spaces.

        if choice == "1":  # Checks whether the user selected option 1.
            add_guest(event_data)  # Calls the add_guest function and passes the event dictionary.

        elif choice == "2":  # Checks whether the user selected option 2.
            display_guests(event_data)  # Calls the display_guests function to show the guest list.

        elif choice == "3":  # Checks whether the user selected option 3.
            update_guest_status(event_data)  # Calls the function that updates a guest's RSVP status.

        elif choice == "4":  # Checks whether the user selected option 4.
            remove_guest(event_data)  # Calls the function that removes a guest from the list.

        elif choice == "5":  # Checks whether the user selected option 5.
            display_guest_statistics(event_data)  # Calls the function that calculates and displays guest statistics.

        elif choice == "6":  # Checks whether the user selected option 6.
            update_guest_attendance(event_data)  # Calls the function that records whether a guest attended.

        elif choice == "7":  # Checks whether the user selected option 7.
            print("Returning to Main Menu...")  # Tells the user they are leaving guest management.
            break  # Exits the while loop and returns control to the main program.

        else:  # Runs if the user enters anything other than options 1 through 7.
            print("Invalid choice. Please try again.")  # Displays an error message and allows the menu to appear again.
