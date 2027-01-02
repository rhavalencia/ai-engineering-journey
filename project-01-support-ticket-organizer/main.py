import csv
import os


def get_customer_name():
    """Return the customer's name."""
    customer_name = input("Enter customer name: ").strip()

    while not customer_name:
        print("Customer name cannot be empty.")
        customer_name = input("Enter customer name: ").strip()
    
    return customer_name

def get_customer_email():
    """Return a valid customer email."""

    while True:
        customer_email = input(
            "Enter customer email: "
        ).strip().lower()

        if (
            "@" in customer_email
            and customer_email.find(".") > customer_email.find("@")
            and " " not in customer_email
        ):
            return customer_email

        print("Invalid email. Please try again.")


def get_customer_age():
    """Prompt for a valid positive integer age."""
    while True:
        try:
            age_input = input("Enter customer age: ").strip()
            customer_age = int(age_input)

            if customer_age <= 0:
                print("Age must be a positive number.")
                continue
            
            if customer_age < 18:
                print("Age must be at least 18.")
                continue

            return customer_age

        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_account_status():
    """Return True if account is active, otherwise False."""
    while True:
        account_status_input = input(
            "Is the account active? (yes/no): "
        ).strip().lower()

        if account_status_input == "yes":
            return True
        elif account_status_input == "no":
            return False

        print("Invalid response. Please enter yes or no.")


def get_customer_message():
    """Return the customer's message."""
    customer_message = input("Enter customer message: ").strip()
        
    while not customer_message:
        print("Customer message cannot be empty.")
        customer_message = input("Enter customer message: ").strip()

    return customer_message


def classify_ticket(message):
    """Classify the ticket based on keywords in the message."""
    categories = {
        "Account Access": ["password", "login"],
        "Payment Issue": ["payment", "billing"],
        "Order Inquiry": ["order", "delivery"],
        "General Inquiry": []
    }

    message = message.lower().strip()
    category = "General Inquiry"

    for cat, keywords in categories.items():
        if any(keyword in message for keyword in keywords):
            return cat

    return category


def display_customer_info(name, email, age, account_status,
                          customer_message, ticket_category):
    """Print the formatted ticket information."""
    print("\nTICKET RECEIVED")
    print("-------------------------")
    print("Customer:", name)
    print("Email:", email)
    print("Customer Age:", age)
    print("Account Status:", "Active" if account_status else "Inactive")
    print("Customer Message:", customer_message)
    print("Ticket Category:", ticket_category)


def save_ticket_to_csv(
    customer_name,
    customer_email,
    customer_age,
    account_status,
    customer_message,
    ticket_category,
    file_path="data/support_tickets.csv"
):
    """Save ticket information to a CSV file."""

    directory = os.path.dirname(file_path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    file_exists = (
        os.path.exists(file_path)
        and os.path.getsize(file_path) > 0
    )

    account_status_text = "Active" if account_status else "Inactive"

    with open(file_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "customer_name",
                "customer_email",
                "customer_age",
                "account_status",
                "customer_message",
                "ticket_category"
            ])

        writer.writerow([
            customer_name,
            customer_email,
            customer_age,
            account_status_text,
            customer_message,
            ticket_category
        ])

    print("\nTicket saved successfully!")    
        
def main():
    """Main program entry point."""
    print("SMART SUPPORT TICKET ORGANIZER")

    customer_name = get_customer_name()
    customer_email = get_customer_email()
    customer_age = get_customer_age()
    account_status = get_account_status()
    customer_message = get_customer_message()
    ticket_category = classify_ticket(customer_message)

    display_customer_info(
        customer_name,
        customer_email,
        customer_age,
        account_status,
        customer_message,
        ticket_category
    )

    save_ticket_to_csv(
        customer_name,
        customer_email,
        customer_age,
        account_status,
        customer_message,
        ticket_category
    )
    
if __name__ == "__main__":
    main()
