print("SMART SUPPORT TICKET ORGANIZER")

customer_name = input("Enter customer name: ")

while True:
    try:
        age_input = input("Enter customer age: ").strip()
        customer_age = int(age_input)

        if customer_age <= 0:
            print("Age must be a positive number.")
        else:
            break

    except ValueError:
        print("Invalid input. Please enter a valid number.")

customer_email = input("Enter customer email: ")
customer_message = input("Enter support message: ")


while True:
    account_status_input = input(
        "Is the account active? (yes/no): "
    ).strip().lower()

    if account_status_input == "yes":
        account_status = True
        break

    elif account_status_input == "no":
        account_status = False
        break

    else:
        print("Invalid response. Please enter yes or no.")

categories = {
    "Account Access": ["password", "login"],
    "Payment Issue": ["payment", "billing"],
    "Order Inquiry": ["order", "delivery"],
    "General Inquiry": []  # fallback category
}

message = customer_message.lower().strip()

category = "General Inquiry"  # default

for cat, keywords in categories.items():
    if any(word in message for word in keywords):
        category = cat
        break


print("\nTICKET RECEIVED")
print("-------------------------")
print("Customer:", customer_name)
print("Customer Age:", customer_age)
print("Email:", customer_email)
print("Message:", customer_message)
print("Category:", category)
print("Active Account:", account_status)

print(type(customer_age))
print(type(account_status))