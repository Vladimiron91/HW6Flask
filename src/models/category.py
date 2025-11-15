from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.models.base import Base, TimestampMixin


class Vote(Base, TimestampMixin):
    __tablename__ = 'votes'

    poll_id: Mapped[int] = mapped_column(ForeignKey('polls.id'), nullable=False)
    option_id: Mapped[int] = mapped_column(ForeignKey('poll_options.id'), nullable=False)
    voter_id: Mapped[int | None] = mapped_column(ForeignKey('users.id'), nullable=True)
    ip_address: Mapped[str] = mapped_column(String(45), nullable=False)  # IPv6 support
    user_agent: Mapped[str] = mapped_column(String(255), nullable=True)

    # Связи
    poll: Mapped["Poll"] = relationship(back_populates="votes")
    option: Mapped["PollOption"] = relationship(back_populates="votes")
    voter: Mapped["User"] = relationship(back_populates="votes")

'''Расширить функциональность существующего API для поддержки категорий вопросов.
Задачи:
Создание модели Category:
Создайте новую модель Category с использованием SQLAlchemy в модуле models.
Модель должна содержать следующие поля:
id: первичный ключ, целое число, авто-инкремент.
name: строка, название категории, не должно быть пустым.
Модель Question должна быть обновлена, чтобы включить ссылку на Category через внешний ключ.
Миграция базы данных:
Создайте новую миграцию для добавления таблицы категорий и обновления таблицы вопросов с использованием Flask-Migrate.
'''
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base, TimestampMixin


class Category(Base):
    __tablename__ = 'categories'
    name: Mapped[str] = mapped_column(String(100), unique=True)

    # связь
    polls: Mapped[list["Poll"]] = relationship("Poll",back_populates="category")