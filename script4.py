# ---------------------------------------------
# Accounting Firm Client Manager
# ---------------------------------------------

import os

# File to store client data
DATA_FILE = "clients.txt"

# Sample data for 10 people
sample_clients = [
    {"id": 1, "name": "Alice Johnson", "balance": 1200.50},
    {"id": 2, "name": "Bob Smith", "balance": -200.00},
    {"id": 3, "name": "Charlie Brown", "balance": 5000.00},
    {"id": 4, "name": "Diana Prince", "balance": 750.75},
    {"id": 5, "name": "Ethan Hunt", "balance": 300.00},
    {"id": 6, "name": "Fiona Gallagher", "balance": -50.25},
    {"id": 7, "name": "George Miller", "balance": 980.00},
    {"id": 8, "name": "Hannah Lee", "balance": 150.00},
    {"id": 9, "name": "Ian Wright", "balance": 2200.00},
    {"id": 10, "name": "Julia Roberts", "balance": 400.40},
]

# ---------------------------------------------
# Function: Save data to file
# ---------------------------------------------
def save_to_file(clients):
    with open(DATA_FILE, "w") as f:
        for c in clients:
            f.write(f"{c['id']},{c['name']},{c['balance']}\n")
    print("Data saved successfully.\n")

# ---------------------------------------------
# Function: Load data from file
# ---------------------------------------------
def load_from_file():
    clients = []
    if not os.path.exists(DATA_FILE):
        print("Data file not found. Creating new file with sample data.\n")
        save_to_file(sample_clients)
        return sample_clients

    with open(DATA_FILE, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            clients.append({
                "id": int(parts[0]),
                "name": parts[1],
                "balance": float(parts[2])
            })
    return clients

# ---------------------------------------------
# Function: Display all clients
# ---------------------------------------------
def display_clients(clients):
    print("\n--- Client List ---")
    for c in clients:
        print(f"ID: {c['id']} | Name: {c['name']} | Balance: £{c['balance']}")
    print()

# ---------------------------------------------
# Function: Search client by ID
# ---------------------------------------------
def search_client(clients):
    cid = int(input("Enter client ID to search: "))
    for c in clients:
        if c["id"] == cid:
            print(f"Client found: {c['name']} | Balance: £{c['balance']}\n")
            return
    print("Client not found.\n")

# ---------------------------------------------
# Function: Update balance
# ---------------------------------------------
def update_balance(clients):
    cid = int(input("Enter client ID to update balance: "))
    for c in clients:
        if c["id"] == cid:
            amount = float(input("Enter amount to add/subtract: "))
            c["balance"] += amount
            print(f"Updated balance: £{c['balance']}\n")
            return
    print("Client not found.\n")

# ---------------------------------------------
# Main Program Loop
# ---------------------------------------------
def main():
    clients = load_from_file()

    while True:
        print("=== Accounting Firm Menu ===")
        print("1. Display all clients")
        print("2. Search client by ID")
        print("3. Update client balance")
        print("4. Save data to file")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_clients(clients)
        elif choice == "2":
            search_client(clients)
        elif choice == "3":
            update_balance(clients)
        elif choice == "4":
            save_to_file(clients)
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.\n")

# Run the program
main()