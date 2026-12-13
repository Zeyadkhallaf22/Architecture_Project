"""Open a connection to DataCenterKPI. The SQL statements stay with the caller."""

from __future__ import annotations

import pyodbc

from database.catalog import connection_string


def open_connection() -> pyodbc.Connection:
    return pyodbc.connect(connection_string(), timeout=10)
