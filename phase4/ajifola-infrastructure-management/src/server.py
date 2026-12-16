
import ipaddress


class Server:
    def __init__(self, name, ip_address, server_type):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Server name cannot be empty.")

        if not isinstance(server_type, str) or not server_type.strip():
            raise ValueError("Server type cannot be empty.")

        self.__validate_ip(ip_address)

        self.__name = name.strip()
        self.__ip_address = ip_address
        self.__server_type = server_type.strip()
        self.__status = "Stopped"

    def __validate_ip(self, ip_address):
        try:
            ipaddress.ip_address(ip_address)
        except ValueError:
            raise ValueError("Invalid IP address.")

    def get_info(self):
        return {
            "name": self.__name,
            "ip_address": self.__ip_address,
            "server_type": self.__server_type,
            "status": self.__status
        }

    def start(self):
        self.__status = "Running"
        return f"{self.__name} started successfully."

    def stop(self):
        self.__status = "Stopped"
        return f"{self.__name} stopped successfully."

    def update_ip(self, new_ip):
        self.__validate_ip(new_ip)
        self.__ip_address = new_ip
        return "IP address updated successfully."
