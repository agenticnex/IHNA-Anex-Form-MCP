from db.db_utils import Base, engine
from db import models

if __name__ == "__main__":
    Base.metadata.create_all(engine)
    print("✅ Tables created.")