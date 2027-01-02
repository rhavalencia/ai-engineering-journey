import csv

with open("data/tickets.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "customer_name",
        "customer_email",
        "customer_age",
        "ticket_category"
    ])
    
    writer.writerows([
    ["Rhavee", "rhavee@email.com", 21, "Account Access"],
    ["John Doe", "john.doe@email.com", 30, "Payment Issue"],
    ["Maria", "maria@email.com", 25, "Order Inquiry"]
    ])


print("CSV file created successfully!")

with open("data/tickets.csv", "r", newline="") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)