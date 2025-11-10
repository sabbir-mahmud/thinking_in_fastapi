# Import type hints for asynchronous generator functions.
# In FastAPI, dependency functions that yield database sessions are async generators.
from typing import AsyncGenerator

# Import async engine and session tools from SQLAlchemy’s async extension.
# - AsyncSession: represents a single database session (for queries/transactions)
# - async_sessionmaker: factory function to create AsyncSession instances
# - create_async_engine: creates the main database engine for async operations
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

# SQLModel is a higher-level ORM built on top of SQLAlchemy,
# combining features of Pydantic (for data validation) and SQLAlchemy (for ORM mapping).
from sqlmodel import SQLModel

# Import your configuration object that holds environment-based settings,
# such as database connection URIs. Typically something like:
# Config.DB_URI = "postgresql+asyncpg://user:password@localhost:5432/mydb"
from src.configs.config import Config

# -----------------------------------------------------------------------------
# 1. Create the async engine
# -----------------------------------------------------------------------------

# The engine is the *core* interface between your application and the database.
# It's responsible for managing database connections and executing SQL.
#
# - `url`: the connection string (e.g. postgresql+asyncpg://...)
# - `echo=True`: makes SQLAlchemy log all SQL statements for debugging.
#   You can disable this in production for performance.
async_engine = create_async_engine(
    url=Config.DB_URI,
    echo=True,
)


# -----------------------------------------------------------------------------
# 2. Initialize the database (create tables)
# -----------------------------------------------------------------------------


# This function is usually called ONCE during startup — it ensures that
# all tables defined in your SQLModel classes exist in the database.
#
# Explanation:
# - `async with async_engine.begin()` creates a connection and starts a transaction.
# - `conn.run_sync(SQLModel.metadata.create_all)` runs a synchronous method
#   inside the async connection. It reflects all your SQLModel classes
#   and creates missing tables in the database.
async def init_db():
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
    # No explicit commit is required; `run_sync` handles schema creation.
    # After this function runs, your database schema is fully ready.


# -----------------------------------------------------------------------------
# 3. Session factory for each request
# -----------------------------------------------------------------------------


# The session is how you interact with the database — like a “context” or
# transaction manager. You create, query, and commit objects through it.
#
# We define `get_session` as an async generator because FastAPI’s dependency
# injection system can “yield” resources and automatically close them afterwards.
async def get_session() -> AsyncGenerator:
    # async_sessionmaker replaces sessionmaker for async operations.
    # - `bind=async_engine`: connects this session factory to our engine.
    # - `class_=AsyncSession`: ensures that async sessions are used.
    # - `expire_on_commit=False`: prevents SQLAlchemy from expiring (clearing)
    #    object attributes after committing, so you can still access them.
    Session = async_sessionmaker(
        bind=async_engine, class_=AsyncSession, expire_on_commit=False
    )

    # `async with` ensures session cleanup after use.
    # When FastAPI calls this dependency, it will yield a session,
    # let your route handler use it, and close it automatically afterwards.
    async with Session() as session:
        yield session
