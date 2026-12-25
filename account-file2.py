
with open("account.txt", "r") as file:
    for line in file:
        parts = line.split()
        
        if len(parts) == 2:
            number, admin = parts
            print(f"The account number is {number} and the surname of the account admin is {admin}")
        else:
            print(f"Warning: Skipping invalid line -> {line.strip()}")
