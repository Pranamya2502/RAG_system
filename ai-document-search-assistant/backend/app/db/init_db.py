from app.db.database import Base, engine

# Import models here
from app.models.document import Document  # noqa: F401
from app.models.search_history import SearchHistory  # noqa: F401


def init_db() -> None:
    Base.metadata.create_all(bind=engine)