from sqlalchemy import create_engine

engine = create_engine('postgresql://user:pass@localhost/dbname', pool_size=10, max_overflow=20, pool_timeout=30)
# rest of the file content