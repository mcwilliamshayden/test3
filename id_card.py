# ID Card Program - Core + Stretch

# Prompt user for input
first_name = input("First name: ")
last_name = input("Last name: ")
email = input("Email address: ")
phone = input("Phone number: ")
job_title = input("Job title: ")
id_number = input("ID Number: ")

# Stretch fields
hair_color = input("Hair color: ")
eye_color = input("Eye color: ")
start_month = input("Starting month: ")
training = input("Completed advanced training? (Yes/No): ")

# Formatting
last_name = last_name.upper()
job_title = job_title.title()
email = email.lower()
training = training.capitalize()

# Display the ID card
print("\nThe ID Card is:")
print("----------------------------------------")
print(f"{last_name}, {first_name}")
print(job_title)
print(f"ID: {id_number}\n")
print(email)
print(phone)
print()
# Align the columns
print(f"Hair: {hair_color:<15} Eyes: {eye_color}")
print(f"Month: {start_month:<14} Training: {training}")
print("----------------------------------------")
