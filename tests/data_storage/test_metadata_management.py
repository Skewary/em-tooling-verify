import pytest

def test_metadata_management():
    import sqlite3, pandas as pd
    conn=sqlite3.connect(":memory:"); pd.DataFrame({"a":[1]}).to_sql("t",conn, index=False); conn.close()
