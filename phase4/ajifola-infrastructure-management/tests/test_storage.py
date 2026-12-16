
import json

import pytest

from src.storage import ServerStorage


@pytest.fixture
def storage(tmp_path):
    storage = ServerStorage()
    storage.data_file = tmp_path / "servers.json"
    return storage


def test_save_servers(storage):
    servers = [
        {
            "name": "Ajifola Web Server",
            "ip_address": "192.168.1.150",
            "server_type": "Web",
            "status": "Stopped"
        }
    ]

    storage.save(servers)

    assert storage.data_file.exists()

    with storage.data_file.open("r", encoding="utf-8") as file:
        saved_data = json.load(file)

    assert saved_data == servers


def test_load_servers(storage):
    servers = [
        {
            "name": "Ajifola Web Server",
            "ip_address": "192.168.1.150",
            "server_type": "Web",
            "status": "Running"
        }
    ]

    storage.save(servers)

    loaded_servers = storage.load()

    assert loaded_servers == servers


def test_load_missing_file(storage):
    assert storage.load() == []


def test_load_invalid_json(storage):
    storage.data_file.parent.mkdir(parents=True, exist_ok=True)
    storage.data_file.write_text("{invalid json", encoding="utf-8")

    with pytest.raises(ValueError):
        storage.load()


def test_load_non_list_json(storage):
    storage.data_file.parent.mkdir(parents=True, exist_ok=True)
    storage.data_file.write_text('{"server": "Ajifola"}', encoding="utf-8")

    with pytest.raises(ValueError):
        storage.load()


def test_create_backup(storage):
    servers = [
        {
            "name": "Ajifola Web Server",
            "ip_address": "192.168.1.150",
            "server_type": "Web",
            "status": "Stopped"
        }
    ]

    storage.save(servers)

    message = storage.create_backup()

    backup_files = list(
        (storage.data_file.parent.parent / "backups").glob(
            "servers_backup_*.json"
        )
    )

    assert len(backup_files) == 1
    assert "Backup created successfully" in message

    with backup_files[0].open("r", encoding="utf-8") as file:
        assert json.load(file) == servers


def test_backup_missing_file(storage):
    with pytest.raises(FileNotFoundError):
        storage.create_backup()
