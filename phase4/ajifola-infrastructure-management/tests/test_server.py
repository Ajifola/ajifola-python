
import pytest

from src.server import Server


def test_server_creation():
    server = Server("Ajifola Web Server", "192.168.1.150", "Web")

    details = server.get_info()

    assert details["name"] == "Ajifola Web Server"
    assert details["ip_address"] == "192.168.1.150"
    assert details["server_type"] == "Web"
    assert details["status"] == "Stopped"


def test_server_start():
    server = Server("Ajifola Web Server", "192.168.1.150", "Web")

    server.start()

    assert server.get_info()["status"] == "Running"


def test_server_stop():
    server = Server("Ajifola Web Server", "192.168.1.150", "Web")

    server.start()
    server.stop()

    assert server.get_info()["status"] == "Stopped"


def test_invalid_ip_address():
    with pytest.raises(ValueError):
        Server("Ajifola Web Server", "999.999.999.999", "Web")


def test_empty_server_name():
    with pytest.raises(ValueError):
        Server("", "192.168.1.150", "Web")


def test_empty_server_type():
    with pytest.raises(ValueError):
        Server("Ajifola Web Server", "192.168.1.150", "")
