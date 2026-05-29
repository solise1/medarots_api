from sqlmodel import SQLModel, Session, create_engine

sqlite_path = "app/db/database.db"
sqlite_url = f"sqlite:///{sqlite_path}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def load_data():
    # TODO
    "app/data/medarots"

# Ensures a single session per request
def get_session():
    with Session(engine) as session:
        yield session
