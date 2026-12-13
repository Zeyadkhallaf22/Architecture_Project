"""SQL Server catalog for the live readings. The tables stay in DataCenterKPI."""

DRIVER = "ODBC Driver 17 for SQL Server"
SERVER = r"MARIAM\MSSQLSERVER03"
NAME = "DataCenterKPI"


def connection_string() -> str:
    return (
        f"DRIVER={{{DRIVER}}};"
        f"SERVER={SERVER};"
        f"DATABASE={NAME};"
        "Trusted_Connection=yes;"
    )
