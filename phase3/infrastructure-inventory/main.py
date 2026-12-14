# Ajifola Infrastructure Inventory Manager

import json
import ipaddress
import os
from pathlib import Path


# JSON inventory storage

DATA_FILE = Path(__file__).with_name("servers.json")


# Initialize empty server inventory

servers = []


# Validate IPv4 addresses

def is_valid_ip(ip):
    try:
        ipaddress.IPv4Address(ip)
        return True

    except ipaddress.AddressValueError:
        return False


# Load servers from JSON with exception handling

def load_servers():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Inventory file not found. Starting with an empty inventory.")
        return []

    except json.JSONDecodeError:
        print("Error: Inventory file contains invalid JSON.")
        return None

    except OSError as error:
        print(f"Error loading inventory: {error}")
        return None


# Save servers using atomic file replacement

def save_servers():
    temp_file = DATA_FILE.with_name(DATA_FILE.name + ".tmp")

    try:
        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(servers, file, indent=4)

            # Flush buffered data
            file.flush()

            # Ensure data is written to disk
            os.fsync(file.fileno())

        # Replace original inventory after successful writing
        temp_file.replace(DATA_FILE)

        return True

    except OSError as error:
        print(f"Error saving inventory: {error}")

        # Remove temporary file if saving failed
        try:
            if temp_file.exists():
                temp_file.unlink()

        except OSError:
            pass

        return False


# Display an individual server

def print_server(server):
    print("Name:", server["name"])
    print("IP Address:", server["ip"])
    print("Status:", server["status"])
    print("---------------------------")


# Display all servers

def view_servers():
    print("\n===== SERVER INVENTORY =====")

    if not servers:
        print("No servers found.")
        return

    for server in servers:
        print_server(server)


# Add a new server

def add_server():
    print("\n===== ADD NEW SERVER =====")

    name = input("Enter server name: ").strip()
    ip = input("Enter server IP address: ").strip()
    status = input("Enter server status (Active/Offline): ").strip().capitalize()

    if not name or not ip:
        print("Server name and IP address cannot be empty.")
        return

    # Prevent duplicate server names

    for server in servers:
        if server["name"].lower() == name.lower():
            print("A server with this name already exists.")
            return

    # Validate IPv4 address

    if not is_valid_ip(ip):
        print("Invalid IP address. Enter a valid IPv4 address.")
        return

    if status not in ["Active", "Offline"]:
        print("Invalid status. Use Active or Offline.")
        return

    new_server = {
        "name": name,
        "ip": ip,
        "status": status
    }

    servers.append(new_server)

    if save_servers():
        print(f"{name} has been added successfully.")
    else:
        servers.pop()
        print("Server was not added. Previous inventory restored.")


# Search for a server

def search_server():
    print("\n===== SEARCH SERVER =====")

    search_name = input("Enter server name: ").strip().lower()

    for server in servers:
        if server["name"].lower() == search_name:
            print("\nServer found!")
            print_server(server)
            return

    print("Server not found.")


# Update an existing server

def update_server():
    print("\n===== UPDATE SERVER =====")

    search_name = input("Enter server name: ").strip().lower()

    for server in servers:
        if server["name"].lower() == search_name:
            print("\nServer found!")
            print("Current IP:", server["ip"])
            print("Current Status:", server["status"])

            old_ip = server["ip"]
            old_status = server["status"]

            new_ip = input(
                "Enter new IP address (press Enter to keep current): "
            ).strip()

            new_status = input(
                "Enter new status (Active/Offline, press Enter to keep current): "
            ).strip().capitalize()

            # Check whether the user requested any changes

            if not new_ip and not new_status:
                print("No changes made.")
                return

            # Validate new IP before making changes

            if new_ip and not is_valid_ip(new_ip):
                print("Invalid IP address. Existing details were retained.")
                return

            # Validate new status before making changes

            if new_status and new_status not in ["Active", "Offline"]:
                print("Invalid status. Use Active or Offline.")
                print("Existing details were retained.")
                return

            # Apply valid changes

            if new_ip:
                server["ip"] = new_ip

            if new_status:
                server["status"] = new_status

            # Save changes

            if save_servers():
                print("\nServer updated successfully.")
            else:
                server["ip"] = old_ip
                server["status"] = old_status
                print("Update failed. Previous server details restored.")

            return

    print("Server not found.")


# Delete a server

def delete_server():
    print("\n===== DELETE SERVER =====")

    search_name = input("Enter server name: ").strip().lower()

    for index, server in enumerate(servers):
        if server["name"].lower() == search_name:
            print("\nServer found!")
            print_server(server)

            confirmation = input(
                "Are you sure you want to delete this server? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":
                deleted_server = servers.pop(index)

                if save_servers():
                    print("Server deleted successfully.")
                else:
                    servers.insert(index, deleted_server)
                    print("Deletion failed. Previous inventory restored.")

            else:
                print("Deletion cancelled.")

            return

    print("Server not found.")


# Infrastructure summary dashboard

def infrastructure_summary():
    print("\n===== INFRASTRUCTURE SUMMARY =====")

    total_servers = len(servers)

    active_servers = 0
    offline_servers = 0

    for server in servers:
        if server["status"] == "Active":
            active_servers += 1

        elif server["status"] == "Offline":
            offline_servers += 1

    if total_servers > 0:
        availability = (active_servers / total_servers) * 100
    else:
        availability = 0

    print("Total Servers:", total_servers)
    print("Active Servers:", active_servers)
    print("Offline Servers:", offline_servers)
    print(f"Server Availability: {availability:.2f}%")


# Main application menu

def main():
    global servers

    # Load inventory only when the application starts

    loaded_servers = load_servers()

    if loaded_servers is None:
        print("Application stopped to protect your inventory data.")
        return

    servers = loaded_servers

    while True:
        print("\n===== AJIFOLA INVENTORY MANAGER =====")
        print("1. View Servers")
        print("2. Add Server")
        print("3. Search Server")
        print("4. Update Server")
        print("5. Delete Server")
        print("6. Infrastructure Summary")
        print("7. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            view_servers()

        elif choice == "2":
            add_server()

        elif choice == "3":
            search_server()

        elif choice == "4":
            update_server()

        elif choice == "5":
            delete_server()

        elif choice == "6":
            infrastructure_summary()

        elif choice == "7":
            print("Thank you for using Ajifola Inventory Manager.")
            break

        else:
            print("Invalid option. Please try again.")


# Start application

if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\nApplication interrupted. Exiting safely.")