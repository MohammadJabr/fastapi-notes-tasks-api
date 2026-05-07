from sqlmodel import SQLModel, Session, create_engine
DATABASE_URL = "sqlite:///notes.db"
engine = create_engine(DATABASE_URL)
def create_db():
    SQLModel.metadata.create_all(engine)
def get_db():
    with Session(engine) as session:
        yield session