```python
# ==========================================
# FUNCTION 1: DISPLAY COMPLETE EVENT SUMMARY
# ==========================================

# Function to display the complete event summary
def display_summary(event_data):
    # Receives the event information dictionary.

    print("\n========== EVENT SUMMARY ==========")
    # Displays the event summary heading.

    # Display event information
    print("\n----- Event Information -----")
    # Displays the event information heading.

    print("Event Name:", event_data.get("event_name", "Not entered"))
    # Retrieves and displays the event name.

    print("Event Type:", event_data.get("event_type", "Not entered"))
    # Retrieves and displays the event type.

    print("Event Date:", event_data.get("event_date", "Not entered"))
    # Retrieves and displays the event date.

    print("Event Location:", event_data.get("event_location", "Not entered"))
    # Retrieves and displays the event location.

    # Get guest information
    guests = event_data.get("guests", [])
    # Retrieves the guest list or uses an empty list if missing.

    # Count guest attendance
    attending = 0
    # Initializes the confirmed guest counter.

    pending = 0
    # Initializes the pending guest counter.

    not_attending = 0
    # Initializes the declined guest counter.

    came = 0
    # Initializes the actual attendance counter.

    did_not_come = 0
    # Initializes the absent guest counter.

    for guest in guests:
        # Loops through every guest in the guest list.

        status = guest["status"].lower()
        # Retrieves the guest's RSVP status and converts it to lowercase.

        if status == "confirmed":
            # Checks whether the guest confirmed attendance.

            attending += 1
            # Increases the confirmed guest counter by one.

        elif status == "pending":
            # Checks whether the guest has not responded.

            pending += 1
            # Increases the pending guest counter by one.

        elif status == "declined":
            # Checks whether the guest declined the invitation.

            not_attending += 1
            # Increases the declined guest counter by one.

        attendance = guest.get("attendance", "").lower()
        # Retrieves the actual attendance status and converts it to lowercase.

        if attendance == "attended":
            # Checks whether the guest actually attended.

            came += 1
            # Increases the attended guest counter by one.

        elif attendance == "absent":
            # Checks whether the guest was absent.

            did_not_come += 1
            # Increases the absent guest counter by one.

    # Display guest information
    print("\n----- Guest Information -----")
    # Displays the guest information heading.

    print("Total Guests:", len(guests))
    # Displays the total number of guests.

    print("Guests Confirmed:", attending)
    # Displays the number of confirmed guests.

    print("Guests Pending:", pending)
    # Displays the number of pending guests.

    print("Guests Not Attending:", not_attending)
    # Displays the number of guests who declined.

    print("Guests Who Came:", came)
    # Displays the number of guests who attended.

    print("Guests Who Did Not Come:", did_not_come)
    # Displays the number of guests who were absent.

    # Get financial information
    budget = event_data.get("budget", 0)
    # Retrieves the original event budget.

    expenses = event_data.get("expenses", [])
    # Retrieves the list of event expenses.

    total_expenses = 0
    # Initializes the total expense amount to zero.

    # Display expenses
    print("\n----- Event Expenses -----")
    # Displays the event expenses heading.

    for expense in expenses:
        # Loops through every expense in the expense list.

        print("Expense:", expense["name"])
        # Displays the expense name.

        print("Category:", expense["category"])
        # Displays the expense category.

        print("Cost: $", expense["cost"])
        # Displays the expense cost.

        total_expenses += float(expense["cost"])
        # Converts the expense cost to a decimal and adds it to the total.

    # Calculate remaining budget
    remaining_budget = float(budget) - total_expenses
    # Subtracts total expenses from the original budget.

    # Display financial summary
    print("\n----- Financial Summary -----")
    # Displays the financial summary heading.

    print(f"Original Budget: ${float(budget):.2f}")
    # Displays the original budget with two decimal places.

    print(f"Total Expenses: ${total_expenses:.2f}")
    # Displays the total expenses with two decimal places.

    print(f"Remaining Budget: ${remaining_budget:.2f}")
    # Displays the remaining budget with two decimal places.

    if remaining_budget < 0:
        # Checks whether expenses exceeded the original budget.

        print("WARNING: You have exceeded your budget!")
        # Displays a warning if the budget was exceeded.

    else:
        # Runs if the remaining budget is zero or greater.

        print("You are within your budget.")
        # Informs the user that the budget has not been exceeded.

    # Get activity information
    activities = event_data.get("activities", [])
    # Retrieves the list of event activities.

    # Display activities
    print("\n----- Event Activities and Schedule -----")
    # Displays the activities and schedule heading.

    # Sort activities according to start time
    activities = sorted(
        activities,
        # Provides the activity list that needs to be sorted.

        key=lambda activity: activity["start_time"]
        # Uses each activity's start time to determine its sorting order.
    )

    if len(activities) == 0:
        # Checks whether the activity list is empty.

        print("No activities have been added.")
        # Displays a message if there are no activities.

    else:
        # Runs when activities exist.

        for number, activity in enumerate(activities, start=1):
            # Loops through activities and numbers them starting at one.

            print("\nActivity", number)
            # Displays the activity number.

            print("Name:", activity["name"])
            # Displays the activity name.

            print("Start Time:", activity["start_time"])
            # Displays the activity start time.

            print("Duration:", activity["duration"])
            # Displays the activity duration.

            print("Description:", activity["description"])
            # Displays the activity description.


# ==========================================
# FUNCTION 2: COLLECT GUEST REVIEWS
# ==========================================

# Function to collect guest reviews
def add_review(event_data):
    # Receives the event information dictionary.

    print("\n========== SUBMIT EVENT REVIEW ==========")
    # Displays the guest review heading.

    # Create a reviews list if one does not exist
    if "reviews" not in event_data:
        # Checks whether a reviews list already exists.

        event_data["reviews"] = []
        # Creates an empty reviews list if one does not exist.

    # Ask for guest name
    while True:
        # Repeats until the guest enters a valid name.

        name = input("Enter your name: ").strip()
        # Collects the guest's name and removes extra spaces.

        if name != "":
            # Checks whether the name is not empty.

            break
            # Exits the loop when a valid name is entered.

        else:
            # Runs if the guest enters an empty name.

            print("Name cannot be empty.")
            # Tells the guest to enter a name.

    # Ask for rating
    while True:
        # Repeats until the guest enters a valid rating.

        rating = input("Rate the event out of 5 stars: ")
        # Collects the guest's rating as text.

        if rating.isdigit() and 1 <= int(rating) <= 5:
            # Checks whether the rating is a number between one and five.

            rating = int(rating)
            # Converts the rating into an integer.

            break
            # Exits the loop after receiving a valid rating.

        else:
            # Runs if the rating is invalid.

            print("Please enter a rating between 1 and 5.")
            # Asks the guest to enter a valid rating.

    # Ask for review information
    favorite = input("What was your favorite part of the event? ")
    # Collects the guest's favorite part of the event.

    least_favorite = input("What was your least favorite part? ")
    # Collects the guest's least favorite part.

    recommendations = input("What recommendations do you have? ")
    # Collects recommendations for future events.

    organizer_opinion = input(
        "What is your opinion on how the event was organized? "
    )
    # Collects the guest's opinion about the event organization.

    # Store review information in a dictionary
    review = {
        # Creates a dictionary to organize the guest's review.

        "name": name,
        # Stores the guest's name.

        "rating": rating,
        # Stores the guest's rating.

        "favorite": favorite,
        # Stores the guest's favorite part.

        "least_favorite": least_favorite,
        # Stores the guest's least favorite part.

        "recommendations": recommendations,
        # Stores the guest's recommendations.

        "organizer_opinion": organizer_opinion
        # Stores the guest's opinion about the organization.
    }

    # Add the review to the reviews list
    event_data["reviews"].append(review)
    # Adds the review dictionary to the reviews list.

    print("\nYour review has been saved successfully!")
    # Confirms that the review was saved.


# ==========================================
# FUNCTION 3: DISPLAY GUEST REVIEWS
# ==========================================

# Function to display reviews from highest rating to lowest
def display_reviews(event_data):
    # Receives the event information dictionary.

    print("\n========== GUEST REVIEWS ==========")
    # Displays the guest reviews heading.

    reviews = event_data.get("reviews", [])
    # Retrieves the reviews list or uses an empty list if missing.

    if len(reviews) == 0:
        # Checks whether there are any reviews.

        print("No reviews have been submitted.")
        # Displays a message if no reviews exist.

        return
        # Exits the function because there are no reviews to display.

    # Sort reviews from highest rating to lowest
    sorted_reviews = sorted(
        reviews,
        # Provides the reviews list that needs to be sorted.

        key=lambda review: review["rating"],
        # Uses each review's rating to determine its sorting order.

        reverse=True
        # Sorts reviews from the highest rating to the lowest.
    )

    # Display each review
    for number, review in enumerate(sorted_reviews, start=1):
        # Loops through the reviews and numbers them starting at one.

        print("\n---------- Review", number, "----------")
        # Displays the review number.

        print("Guest Name:", review["name"])
        # Displays the guest's name.

        print("Rating:", review["rating"], "/ 5 Stars")
        # Displays the guest's rating out of five stars.

        print("Favorite Part:", review["favorite"])
        # Displays the guest's favorite part of the event.

        print("Least Favorite Part:", review["least_favorite"])
        # Displays the guest's least favorite part.

        print("Recommendations:", review["recommendations"])
        # Displays the guest's recommendations.

        print("Organizer Opinion:", review["organizer_opinion"])
        # Displays the guest's opinion about the organization.


# ==========================================
# FUNCTION 4: MAIN SUMMARY AND REVIEWS MENU
# ==========================================

# Main function called by main.py
def view_summary_and_reviews(event_data):
    # Receives the event information from the main program.

    while True:
        # Keeps displaying the menu until the user chooses to exit.

        print("\n========== SUMMARY AND REVIEWS ==========")
        # Displays the summary and reviews menu heading.

        print("1. Display Event Summary")
        # Displays option one for viewing the event summary.

        print("2. Submit a Guest Review")
        # Displays option two for submitting a guest review.

        print("3. Display Guest Reviews")
        # Displays option three for viewing guest reviews.

        print("4. Return to Main Menu")
        # Displays option four for returning to the main menu.

        choice = input("\nEnter your choice (1-4): ")
        # Collects the user's menu selection.

        if choice == "1":
            # Checks whether the user selected option one.

            display_summary(event_data)
            # Calls the function that displays the event summary.

        elif choice == "2":
            # Checks whether the user selected option two.

            add_review(event_data)
            # Calls the function that collects guest reviews.

        elif choice == "3":
            # Checks whether the user selected option three.

            display_reviews(event_data)
            # Calls the function that displays guest reviews.

        elif choice == "4":
            # Checks whether the user selected option four.

            print("Returning to Main Menu...")
            # Displays a message before returning to main.py.

            break
            # Stops the menu loop and exits the module.

        else:
            # Runs if the user enters an invalid menu selection.

            print("Invalid choice. Please try again.")
            # Tells the user to enter a valid option.
```
