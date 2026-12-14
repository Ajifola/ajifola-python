
import unittest
import sys
import json
import tempfile
import runpy

from pathlib import Path
from unittest.mock import patch
from io import StringIO
from contextlib import redirect_stdout

# Allow Python to find main.py
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import main


class TestIPValidation(unittest.TestCase):

    def test_valid_ip(self):
        self.assertTrue(main.is_valid_ip("192.168.1.10"))

    def test_invalid_ip(self):
        self.assertFalse(main.is_valid_ip("192.168.1.999"))


class TestServerOperations(unittest.TestCase):

    def setUp(self):
        self.original_servers = main.servers
        main.servers = []

    def tearDown(self):
        main.servers = self.original_servers

    def test_add_server(self):
        user_input = [
            "Test Server",
            "192.168.1.60",
            "Active"
        ]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers", return_value=True):
                main.add_server()

        self.assertEqual(len(main.servers), 1)
        self.assertEqual(main.servers[0]["name"], "Test Server")
        self.assertEqual(main.servers[0]["ip"], "192.168.1.60")
        self.assertEqual(main.servers[0]["status"], "Active")

    def test_reject_empty_server_name(self):
        user_input = ["", "192.168.1.70", "Active"]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers") as mock_save:
                main.add_server()

        self.assertEqual(len(main.servers), 0)
        mock_save.assert_not_called()

    def test_reject_empty_ip(self):
        user_input = ["Test Server", "", "Active"]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers") as mock_save:
                main.add_server()

        self.assertEqual(len(main.servers), 0)
        mock_save.assert_not_called()

    def test_reject_invalid_server_status(self):
        user_input = ["Test Server", "192.168.1.70", "Running"]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers") as mock_save:
                main.add_server()

        self.assertEqual(len(main.servers), 0)
        mock_save.assert_not_called()

    def test_reject_duplicate_server(self):
        main.servers.append({
            "name": "Test Server",
            "ip": "192.168.1.60",
            "status": "Active"
        })

        user_input = ["test server", "192.168.1.61", "Offline"]
        output = StringIO()

        with redirect_stdout(output):
            with patch("builtins.input", side_effect=user_input):
                main.add_server()

        self.assertEqual(len(main.servers), 1)
        self.assertIn(
            "A server with this name already exists.",
            output.getvalue()
        )

    def test_reject_invalid_ip(self):
        user_input = ["Test Server", "192.168.1.999", "Active"]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers") as mock_save:
                main.add_server()

        self.assertEqual(len(main.servers), 0)
        mock_save.assert_not_called()

    def test_search_server(self):
        main.servers.append({
            "name": "Test Server",
            "ip": "192.168.1.60",
            "status": "Active"
        })

        output = StringIO()

        with redirect_stdout(output):
            with patch("builtins.input", return_value="test server"):
                main.search_server()

        self.assertIn("Server found!", output.getvalue())

    def test_update_server(self):
        main.servers.append({
            "name": "Test Server",
            "ip": "192.168.1.60",
            "status": "Active"
        })

        user_input = ["Test Server", "192.168.1.61", "Offline"]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers", return_value=True):
                main.update_server()

        self.assertEqual(main.servers[0]["ip"], "192.168.1.61")
        self.assertEqual(main.servers[0]["status"], "Offline")

    def test_update_server_without_changes(self):
        main.servers.append({
            "name": "Test Server",
            "ip": "192.168.1.60",
            "status": "Active"
        })

        user_input = ["Test Server", "", ""]
        output = StringIO()

        with redirect_stdout(output):
            with patch("builtins.input", side_effect=user_input):
                with patch("main.save_servers") as mock_save:
                    main.update_server()

        self.assertEqual(main.servers[0]["ip"], "192.168.1.60")
        self.assertEqual(main.servers[0]["status"], "Active")
        self.assertIn("No changes made.", output.getvalue())
        mock_save.assert_not_called()

    def test_reject_invalid_update_status(self):
        main.servers.append({
            "name": "Test Server",
            "ip": "192.168.1.60",
            "status": "Active"
        })

        user_input = ["Test Server", "", "Running"]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers") as mock_save:
                main.update_server()

        self.assertEqual(main.servers[0]["status"], "Active")
        self.assertEqual(main.servers[0]["ip"], "192.168.1.60")
        mock_save.assert_not_called()

    def test_delete_server(self):
        main.servers.append({
            "name": "Test Server",
            "ip": "192.168.1.60",
            "status": "Active"
        })

        user_input = ["Test Server", "yes"]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers", return_value=True):
                main.delete_server()

        self.assertEqual(len(main.servers), 0)

    def test_add_server_save_failure(self):
        user_input = ["Test Server", "192.168.1.60", "Active"]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers", return_value=False):
                main.add_server()

        self.assertEqual(len(main.servers), 0)

    def test_update_server_save_failure(self):
        main.servers.append({
            "name": "Test Server",
            "ip": "192.168.1.60",
            "status": "Active"
        })

        user_input = ["Test Server", "192.168.1.61", "Offline"]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers", return_value=False):
                main.update_server()

        self.assertEqual(main.servers[0]["ip"], "192.168.1.60")
        self.assertEqual(main.servers[0]["status"], "Active")

    def test_delete_server_save_failure(self):
        main.servers.append({
            "name": "Test Server",
            "ip": "192.168.1.60",
            "status": "Active"
        })

        user_input = ["Test Server", "yes"]

        with patch("builtins.input", side_effect=user_input):
            with patch("main.save_servers", return_value=False):
                main.delete_server()

        self.assertEqual(len(main.servers), 1)
        self.assertEqual(main.servers[0]["name"], "Test Server")


class TestInventoryLoading(unittest.TestCase):

    def test_load_missing_file(self):
        with patch("builtins.open", side_effect=FileNotFoundError):
            result = main.load_servers()

        self.assertEqual(result, [])

    def test_load_corrupted_json(self):
        with patch(
            "builtins.open",
            return_value=StringIO("{invalid json}")
        ):
            result = main.load_servers()

        self.assertIsNone(result)

    def test_load_file_access_error(self):
        with patch("builtins.open", side_effect=PermissionError):
            result = main.load_servers()

        self.assertIsNone(result)


class TestAtomicSaving(unittest.TestCase):

    def setUp(self):
        self.original_servers = main.servers

        main.servers = [
            {
                "name": "Test Server",
                "ip": "192.168.1.60",
                "status": "Active"
            }
        ]

    def tearDown(self):
        main.servers = self.original_servers

    def test_atomic_save_success(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            inventory_file = Path(temp_dir) / "servers.json"

            with patch("main.DATA_FILE", inventory_file):
                result = main.save_servers()

            self.assertTrue(result)
            self.assertTrue(inventory_file.exists())

            with open(inventory_file, "r", encoding="utf-8") as file:
                saved_data = json.load(file)

            self.assertEqual(saved_data, main.servers)

    def test_atomic_save_failure_preserves_original(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            inventory_file = Path(temp_dir) / "servers.json"

            original_data = [
                {
                    "name": "Original Server",
                    "ip": "192.168.1.25",
                    "status": "Active"
                }
            ]

            with open(inventory_file, "w", encoding="utf-8") as file:
                json.dump(original_data, file)

            with patch("main.DATA_FILE", inventory_file):
                with patch.object(
                    Path,
                    "replace",
                    side_effect=OSError("Simulated replacement failure")
                ):
                    result = main.save_servers()

            self.assertFalse(result)

            with open(inventory_file, "r", encoding="utf-8") as file:
                preserved_data = json.load(file)

            self.assertEqual(preserved_data, original_data)

            temp_file = inventory_file.with_name(
                inventory_file.name + ".tmp"
            )

            self.assertFalse(temp_file.exists())


class TestApplicationControls(unittest.TestCase):

    def test_menu_accepts_whitespace_around_choice(self):
        output = StringIO()

        with redirect_stdout(output):
            with patch("main.load_servers", return_value=[]):
                with patch("builtins.input", return_value=" 7 "):
                    main.main()

        self.assertIn(
            "Thank you for using Ajifola Inventory Manager.",
            output.getvalue()
        )
        self.assertNotIn("Invalid option", output.getvalue())

    def test_keyboard_interrupt_exits_cleanly(self):
        output = StringIO()

        with redirect_stdout(output):
            with patch("builtins.open", return_value=StringIO("[]")):
                with patch(
                    "builtins.input",
                    side_effect=KeyboardInterrupt
                ):
                    runpy.run_path(main.__file__, run_name="__main__")

        self.assertIn(
            "Application interrupted. Exiting safely.",
            output.getvalue()
        )


if __name__ == "__main__":
    unittest.main()
