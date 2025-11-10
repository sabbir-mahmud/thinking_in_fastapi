import uuid
from datetime import datetime
from enum import Enum
from typing import List, Optional

import sqlalchemy.dialects.postgresql as pg
from sqlalchemy import event, func
from sqlmodel import Column, Field, Relationship, SQLModel


class UserRole(str, Enum):
    USER = "user"
    ADMIN = "admin"
    STAFF = "staff"


class User(SQLModel, table=True):
    """
    Represents an application user.
    """

    __tablename__ = "users"

    # --- Core fields ---
    uid: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(pg.UUID(as_uuid=True), primary_key=True, nullable=False),
        description="Unique public identifier for the user.",
    )

    email: str = Field(
        sa_column=Column(pg.VARCHAR(120), unique=True, nullable=False, index=True),
        description="User email address, must be unique.",
    )

    first_name: Optional[str] = Field(
        sa_column=Column(pg.VARCHAR(50)),
        description="User’s first name.",
    )

    last_name: Optional[str] = Field(
        sa_column=Column(pg.VARCHAR(50)),
        description="User’s last name.",
    )

    role: UserRole = Field(
        default=UserRole.USER,
        sa_column=Column(
            pg.VARCHAR(20), nullable=False, server_default=UserRole.USER.value
        ),
        description="User’s role within the system.",
    )

    is_verified: bool = Field(
        default=False,
        sa_column=Column(pg.BOOLEAN, nullable=False, server_default="false"),
        description="Flag indicating whether the user has verified their account.",
    )

    password_hash: str = Field(
        sa_column=Column(pg.VARCHAR(255), nullable=False),
        description="Hashed password, never store raw passwords!",
        exclude=True,
    )

    # --- Timestamps ---
    created_at: datetime = Field(
        sa_column=Column(
            pg.TIMESTAMP(timezone=True), server_default=func.now(), nullable=False
        ),
        description="Timestamp when the user was created.",
    )

    updated_at: datetime = Field(
        sa_column=Column(
            pg.TIMESTAMP(timezone=True),
            server_default=func.now(),
            onupdate=func.now(),
            nullable=False,
        ),
        description="Timestamp when the user was last updated.",
    )

    # --- Repr & Utility ---
    def __repr__(self):
        return f"<User {self.email!r}>"
