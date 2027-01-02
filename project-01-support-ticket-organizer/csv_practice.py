import csv

with open("data/tickets.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "customer_name",
        "customer_email",
        "customer_age",
        "ticket_category"
    ])

print("CSV file created successfully!")