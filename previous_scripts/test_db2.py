# ...existing code...
"""Unit tests for db2.save_user.

This module verifies that save_user opens the expected SQLite database file
and executes the correct parameterized INSERT statement. Tests patch sqlite3.connect
to avoid real disk I/O and to assert interactions with the DB API.

Notes:
- Uses the pytest `mocker` fixture to patch `sqlite3.connect`.
- No real database file is created or modified because the connection is mocked.
"""
from db2 import save_user

def test_save_user(mocker):
    """Ensure save_user calls sqlite3.connect and executes the expected SQL.

    The test patches sqlite3.connect and inspects the returned mock to verify:
    - connect was called with the "users.db" filename.
    - the cursor's execute method was called with the correct SQL and parameters.
    """
    # Patch the sqlite3.connect function so no real DB file is used.
    # `mock_conn` is the mocked connect callable; its return_value simulates a Connection.
    mock_conn = mocker.patch("sqlite3.connect")
    # The cursor used by save_user is obtained via conn.cursor(); get that mock.
    mock_cursor = mock_conn.return_value.cursor.return_value

    # Call the function under test with representative arguments.
    save_user("Alice", 30)

    # Verify the connection was opened to the expected file.
    mock_conn.assert_called_once_with("users.db")
    # Verify the parameterized INSERT was executed with the provided values.
    mock_cursor.execute.assert_called_once_with(
        "INSERT INTO users (name, age) VALUES (?, ?)", ("Alice", 30)
    )
# ...existing code...