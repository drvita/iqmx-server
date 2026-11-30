from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import settings

def build_engine_kwargs(database_type: str) -> dict:
    """Construye los argumentos del engine SQLAlchemy con validación y reciclado de conexiones."""
    if database_type == "sqlite":
        return {
            "connect_args": {"check_same_thread": False},
            "pool_pre_ping": True,
        }

    return {
        "connect_args": {
            "connect_timeout": 10,
            "keepalives": 1,
            "keepalives_idle": 30,
            "keepalives_interval": 10,
            "keepalives_count": 5,
        },
        "pool_pre_ping": True,
        "pool_recycle": 300,
        "pool_size": 5,
        "max_overflow": 10,
        "pool_timeout": 30,
    }


engine = create_engine(
    settings.db_url,
    **build_engine_kwargs(settings.DATABASE_TYPE),
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    """
    Dependency para inyectar sesiones en endpoints
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
