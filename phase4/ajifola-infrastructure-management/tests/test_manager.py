
import pytest

from src.manager import ServerManager


@pytest.fixture
def manager(tmp_path):
    manager = ServerManager()

    # Clear servers loaded from the real project data.
    manager.servers.clear()

    # Redirect test storage to a temporary file.
    manager.storage.data_file = tmp_path / "servers.json"

    return manager


def test_add_server(manager):
    message = manager.add_server(
        "Ajifola Web Server",
        "192.168.1.150",
        "Web"
    )

    assert message == "Ajifola Web Server added successfully."
    assert len(manager.list_servers()) == 1


def test_prevent_duplicate_server(manager):
    manager.add_server(
        "Ajifola Web Server",
        "192.168.1.150",
        "Web"
    )

    with pytest.raises(ValueError):
        manager.add_server(
            "ajifola web server",
            "192.168.1.151",
            "Web"
        )


def test_find_server_case_insensitive(manager):
    manager.add_server(
        "Ajifola Web Server",
        "192.168.1.150",
        "Web"
    )

    server = manager.find_server("ajifola web server")

    assert server is not None
    assert server.get_info()["name"] == "Ajifola Web Server"


def test_update_server_ip(manager):
    manager.add_server(
        "Ajifola Web Server",
        "192.168.1.150",
        "Web"
    )

    manager.update_server_ip(
        "Ajifola Web Server",
        "192.168.1.200"
    )

    server = manager.find_server("Ajifola Web Server")

    assert server.get_info()["ip_address"] == "192.168.1.200"


def test_delete_server(manager):
    manager.add_server(
        "Ajifola Web Server",
        "192.168.1.150",
        "Web"
    )

    message = manager.delete_server("Ajifola Web Server")

    assert message == "Ajifola Web Server removed successfully."
    assert len(manager.list_servers()) == 0


def test_start_server(manager):
    manager.add_server(
        "Ajifola Web Server",
        "192.168.1.150",
        "Web"
    )

    manager.start_server("Ajifola Web Server")

    server = manager.find_server("Ajifola Web Server")

    assert server.get_info()["status"] == "Running"


def test_stop_server(manager):
    manager.add_server(
        "Ajifola Web Server",
        "192.168.1.150",
        "Web"
    )

    manager.start_server("Ajifola Web Server")
    manager.stop_server("Ajifola Web Server")

    server = manager.find_server("Ajifola Web Server")

    assert server.get_info()["status"] == "Stopped"


def test_missing_server(manager):
    assert manager.find_server("Unknown Server") is None


def test_start_already_running_server(manager):
    manager.add_server(
        "Ajifola Web Server",
        "192.168.1.150",
        "Web"
    )

    manager.start_server("Ajifola Web Server")

    message = manager.start_server("Ajifola Web Server")

    assert message == "Ajifola Web Server is already running."


def test_stop_already_stopped_server(manager):
    manager.add_server(
        "Ajifola Web Server",
        "192.168.1.150",
        "Web"
    )

    message = manager.stop_server("Ajifola Web Server")

    assert message == "Ajifola Web Server is already stopped."
