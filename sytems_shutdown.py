correct_key = "Admin123"
attempts = 3

while attempts > 0:
    user_input=input(f"Enter system key {attempts} attempts left:")
    if user_input == correct_key:
        print("Access Granted! Welcome to the system!")
        break
    else:
        attempts -= 1
        print("Incorrect Key.")
    if attempts == 0:
        print("Security BREACH: System shutting down...")
        exit()
    print("Proceeding with administrative tasks...")