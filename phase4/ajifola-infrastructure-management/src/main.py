
from src.manager import ServerManager


def display_menu():
    print("\n===== AJIFOLA INFRASTRUCTURE MANAGEMENT SYSTEM =====")
    print("1. Add Server")
    print("2. List Servers")
    print("3. Find Server")
    print("4. Update Server IP")
    print("5. Delete Server")
    print("6. Start Server")
    print("7. Stop Server")
    print("8. Create Backup")
    print("9. Exit")


def main():
    manager = ServerManager()

    while True:
        display_menu()

        choice = input("\nEnter your choice (1-9): ").strip()

        if choice == "1":
            print("\n--- ADD NEW SERVER ---")

            name = input("Enter server name: ").strip()
            ip_address = input("Enter IP address: ").strip()
            server_type = input("Enter server type: ").strip()

            try:
                message = manager.add_server(
                    name,
                    ip_address,
                    server_type
                )
                print(message)

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            print("\n--- REGISTERED SERVERS ---")

            servers = manager.list_servers()

            if not servers:
                print("No servers found.")

            else:
                for server in servers:
                    print("-" * 40)
                    print(f"Name:       {server['name']}")
                    print(f"IP Address: {server['ip_address']}")
                    print(f"Type:       {server['server_type']}")
                    print(f"Status:     {server['status']}")

                print("-" * 40)
                print(f"Total servers: {len(servers)}")

        elif choice == "3":
            print("\n--- FIND SERVER ---")

            name = input("Enter server name: ").strip()

            server = manager.find_server(name)

            if server is None:
                print("Server not found.")

            else:
                details = server.get_info()

                print("\nServer found!")
                print("-" * 40)
                print(f"Name:       {details['name']}")
                print(f"IP Address: {details['ip_address']}")
                print(f"Type:       {details['server_type']}")
                print(f"Status:     {details['status']}")
                print("-" * 40)

        elif choice == "4":
            print("\n--- UPDATE SERVER IP ---")

            name = input("Enter server name: ").strip()
            new_ip = input("Enter new IP address: ").strip()

            try:
                message = manager.update_server_ip(name, new_ip)
                print(message)

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "5":
            print("\n--- DELETE SERVER ---")

            name = input("Enter server name to delete: ").strip()

            confirmation = input(
                f"Are you sure you want to delete '{name}'? (yes/no): "
            ).strip().casefold()

            if confirmation == "yes":
                message = manager.delete_server(name)
                print(message)

            elif confirmation == "no":
                print("Deletion cancelled.")

            else:
                print("Invalid confirmation. Deletion cancelled.")

        elif choice == "6":
            print("\n--- START SERVER ---")

            name = input("Enter server name to start: ").strip()

            message = manager.start_server(name)
            print(message)

        elif choice == "7":
            print("\n--- STOP SERVER ---")

            name = input("Enter server name to stop: ").strip()

            message = manager.stop_server(name)
            print(message)

        elif choice == "8":
            print("\n--- CREATE BACKUP ---")

            try:
                message = manager.backup_servers()
                print(message)

            except FileNotFoundError as error:
                print(f"Error: {error}")

        elif choice == "9":
            print("Exiting Ajifola Infrastructure Management System.")
            break

        else:
            print("Invalid choice. Please select between 1 and 9.")


if __name__ == "__main__":
    main()
