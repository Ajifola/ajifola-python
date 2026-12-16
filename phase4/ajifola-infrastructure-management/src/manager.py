
from src.server import Server
from src.storage import ServerStorage


class ServerManager:
    def __init__(self):
        self.servers = []
        self.storage = ServerStorage()

        # Load previously saved servers
        saved_servers = self.storage.load()

        for data in saved_servers:
            server = Server(
                data["name"],
                data["ip_address"],
                data["server_type"]
            )

            if data["status"] == "Running":
                server.start()

            self.servers.append(server)

    def save_servers(self):
        server_data = self.list_servers()
        self.storage.save(server_data)

    def add_server(self, name, ip_address, server_type):
        if any(
            server.get_info()["name"].casefold() == name.casefold()
            for server in self.servers
        ):
            raise ValueError(f"Server '{name}' already exists.")

        server = Server(name, ip_address, server_type)
        self.servers.append(server)

        self.save_servers()

        return f"{name} added successfully."

    def list_servers(self):
        return [server.get_info() for server in self.servers]

    def find_server(self, name):
        for server in self.servers:
            if server.get_info()["name"].casefold() == name.casefold():
                return server

        return None

    def update_server_ip(self, name, new_ip):
        server = self.find_server(name)

        if server is None:
            return "Server not found."

        server.update_ip(new_ip)
        self.save_servers()

        return f"{name} IP address updated successfully."

    def delete_server(self, name):
        server = self.find_server(name)

        if server is None:
            return "Server not found."

        self.servers.remove(server)
        self.save_servers()

        return f"{name} removed successfully."

    def backup_servers(self):
        return self.storage.create_backup()

    def start_server(self, name):
        server = self.find_server(name)

        if server is None:
            return "Server not found."

        if server.get_info()["status"] == "Running":
            return f"{name} is already running."

        message = server.start()
        self.save_servers()

        return message

    def stop_server(self, name):
        server = self.find_server(name)

        if server is None:
            return "Server not found."

        if server.get_info()["status"] == "Stopped":
            return f"{name} is already stopped."

        message = server.stop()
        self.save_servers()

        return message
