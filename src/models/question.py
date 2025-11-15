from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base, TimestampMixin


class Category(Base, TimestampMixin):
    __tablename__ = "categories"

    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)

    # связь с вопросами
    questions: Mapped[list["Question"]] = relationship(
        back_populates="category",
        cascade="all, delete-orphan"
    )