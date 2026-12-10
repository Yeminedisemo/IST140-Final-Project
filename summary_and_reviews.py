# ==========================================
# FUNCTION 1: DISPLAY COMPLETE EVENT SUMMARY
# ==========================================
# Displays all event information, guest statistics,
# financial information, expenses, and scheduled activities.

def display_summary(event_data):

    print("\n========== EVENT SUMMARY ==========")

    # Display general event information
    print("\n----- Event Information -----")
    print("Event Name:", event_data.get("event_name", "Not entered"))
    print("Event Type:", event_data.get("event_type", "Not entered"))
    print("Event Date:", event_data.get("event_date", "Not entered"))
    print("Event Location:", event_data.get("event_location", "Not entered"))

    # Calculate guest RSVP and actual attendance statistics
    guests = event_data.get("guests", [])
    attending = 0
    pending = 0
    not_attending = 0
    came = 0
    did_not_come = 0

    for guest in guests:
        status = guest["status"].lower()

        if status == "confirmed":
            attending += 1
        elif status == "pending":
            pending += 1
        elif status == "declined":
            not_attending += 1

        attendance = guest.get("attendance", "").lower()

        if attendance == "attended":
            came += 1
        elif attendance == "absent":
            did_not_come += 1

    # Display guest information and attendance statistics
    print("\n----- Guest Information -----")
    print("Total Guests:", len(guests))
    print("Guests Confirmed:", attending)
    print("Guests Pending:", pending)
    print("Guests Not Attending:", not_attending)
    print("Guests Who Came:", came)
    print("Guests Who Did Not Come:", did_not_come)

    # Retrieve event budget and calculate total expenses
    budget = event_data.get("budget", 0)
    expenses = event_data.get("expenses", [])
    total_expenses = 0

    # Display individual event expenses
    print("\n----- Event Expenses -----")

    for expense in expenses:
        print("Expense:", expense["name"])
        print("Category:", expense["category"])
        print("Cost: $", expense["cost"])

        total_expenses += float(expense["cost"])

    # Calculate and display the remaining event budget
    remaining_budget = float(budget) - total_expenses

    print("\n----- Financial Summary -----")
    print(f"Original Budget: ${float(budget):.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Budget: ${remaining_budget:.2f}")

    # Check whether the event has exceeded its budget
    if remaining_budget < 0:
        print("WARNING: You have exceeded your budget!")
    else:
        print("You are within your budget.")

    # Retrieve and organize the event activities
    activities = event_data.get("activities", [])

    print("\n----- Event Activities and Schedule -----")

    # Sort activities according to their scheduled start times
    activities = sorted(
        activities,
        key=lambda activity: activity["start_time"]
    )

    # Display activities or notify the user if none exist
    if len(activities) == 0:
        print("No activities have been added.")

    else:
        for number, activity in enumerate(activities, start=1):
            print("\nActivity", number)
            print("Name:", activity["name"])
            print("Start Time:", activity["start_time"])
            print("Duration:", activity["duration"])
            print("Description:", activity["description"])

# ==========================================
# FUNCTION 2: COLLECT GUEST REVIEWS
# ==========================================
# Collects guest feedback, validates the information,
# and saves each review in the event data dictionary.

def add_review(event_data):

    print("\n========== SUBMIT EVENT REVIEW ==========")

    # Create a reviews list if one does not already exist
    if "reviews" not in event_data:
        event_data["reviews"] = []

    # Collect and validate the guest's name
    while True:
        name = input("Enter your name: ").strip()

        if name != "":
            break
        else:
            print("Name cannot be empty.")

    # Collect and validate the guest's rating
    while True:
        rating = input("Rate the event out of 5 stars: ")

        if rating.isdigit() and 1 <= int(rating) <= 5:
            rating = int(rating)
            break
        else:
            print("Please enter a rating between 1 and 5.")

    # Collect detailed feedback about the event
    favorite = input("What was your favorite part of the event? ")
    least_favorite = input("What was your least favorite part? ")
    recommendations = input("What recommendations do you have? ")

    organizer_opinion = input(
        "What is your opinion on how the event was organized? "
    )

    # Store all collected feedback in a review dictionary
    review = {
        "name": name,
        "rating": rating,
        "favorite": favorite,
        "least_favorite": least_favorite,
        "recommendations": recommendations,
        "organizer_opinion": organizer_opinion
    }

    # Save the completed review in the event's reviews list
    event_data["reviews"].append(review)

    print("\nYour review has been saved successfully!")

# ==========================================
# FUNCTION 3: DISPLAY GUEST REVIEWS
# ==========================================
# Retrieves saved guest reviews, sorts them from highest
# to lowest rating, and displays their feedback.

def display_reviews(event_data):

    print("\n========== GUEST REVIEWS ==========")

    # Retrieve existing guest reviews
    reviews = event_data.get("reviews", [])

    # Check whether any reviews have been submitted
    if len(reviews) == 0:
        print("No reviews have been submitted.")
        return

    # Sort reviews from the highest rating to the lowest
    sorted_reviews = sorted(
        reviews,
        key=lambda review: review["rating"],
        reverse=True
    )

    # Display each guest review and its feedback
    for number, review in enumerate(sorted_reviews, start=1):
        print("\n---------- Review", number, "----------")
        print("Guest Name:", review["name"])
        print("Rating:", review["rating"], "/ 5 Stars")
        print("Favorite Part:", review["favorite"])
        print("Least Favorite Part:", review["least_favorite"])
        print("Recommendations:", review["recommendations"])
        print("Organizer Opinion:", review["organizer_opinion"])

# ==========================================
# FUNCTION 4: MAIN SUMMARY AND REVIEWS MENU
# ==========================================
# Provides a menu that allows users to view the event
# summary, submit reviews, display reviews, or return
# to the main program menu.

def view_summary_and_reviews(event_data):

    while True:
        print("\n========== SUMMARY AND REVIEWS ==========")

        # Display the available summary and review options
        print("1. Display Event Summary")
        print("2. Submit a Guest Review")
        print("3. Display Guest Reviews")
        print("4. Return to Main Menu")

        # Collect the user's menu selection
        choice = input("\nEnter your choice (1-4): ")

        # Execute the selected menu option
        if choice == "1":
            display_summary(event_data)

        elif choice == "2":
            add_review(event_data)

        elif choice == "3":
            display_reviews(event_data)

        elif choice == "4":
            print("Returning to Main Menu...")
            break

        # Handle invalid menu selections
        else:
            print("Invalid choice. Please try again.")
