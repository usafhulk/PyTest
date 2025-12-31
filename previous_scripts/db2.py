# ...existing code...
"""Simple persistence helpers for user records using SQLite.

This module provides a minimal helper to persist a user's name and age
to an on-disk SQLite database file ("users.db").

Notes, assumptions, and side effects:
- The "users" table must already exist with at least the columns (name, age).
  If the table is missing or has an incompatible schema, sqlite3.OperationalError
  will be raised by sqlite3.
- This function performs synchronous disk I/O and commits immediately.
- No input validation, transactions beyond the single commit, or retry logic
  is performed. Callers should handle sqlite3 exceptions (e.g., OperationalError,
  DatabaseError, IntegrityError) as needed.
"""
import sqlite3  # stdlib DB-API compatible SQLite client


def save_user(name, age):
    """Insert a user record into the local SQLite database.

    Parameters
    ----------
    name : str
        User's name; stored into the "name" column of the "users" table.
    age : int
        User's age; stored into the "age" column of the "users" table.

    Returns
    -------
    None

    Raises
    ------
    sqlite3.Error
        Any SQLite-related error (OperationalError, IntegrityError, etc.) is
        propagated to the caller; the function does not catch DB exceptions.
    """
    # Open a connection to the file-based SQLite database.
    # `conn` is a Connection object used to execute statements and commit.
    conn = sqlite3.connect("users.db")

    # Obtain a cursor for executing SQL statements.
    # `cursor` exposes execute/fetch methods bound to `conn`.
    cursor = conn.cursor()

    # Parameterized INSERT to avoid SQL injection and ensure proper binding.
    # Uses positional parameters (?, ?) per DB-API.
    cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", (name, age))

    # Persist the change to disk. This commits the current transaction.
    conn.commit()

    # Close the connection and free resources. After this call `conn` is unusable.
    conn.close()
# ...existing code...