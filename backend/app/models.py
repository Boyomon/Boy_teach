import uuid
from datetime import datetime, timezone
from sqlalchemy import String, Integer, Text, DateTime, ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column
from .database import Base
def uid(): return str(uuid.uuid4())
class User(Base):
    __tablename__="users"
    id: Mapped[str]=mapped_column(String(36),primary_key=True,default=uid)
    full_name: Mapped[str]=mapped_column(String(150))
    email: Mapped[str]=mapped_column(String(255),unique=True,index=True)
    password_hash: Mapped[str]=mapped_column(String(255))
    role: Mapped[str]=mapped_column(String(20),default="student")
    grade: Mapped[int]=mapped_column(Integer,default=5)
    created_at: Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc))
class Conversation(Base):
    __tablename__="conversations"
    id: Mapped[str]=mapped_column(String(36),primary_key=True,default=uid)
    user_id: Mapped[str]=mapped_column(ForeignKey("users.id"),index=True)
    subject: Mapped[str]=mapped_column(String(100)); grade: Mapped[int]=mapped_column(Integer)
    title: Mapped[str]=mapped_column(String(200),default="Yangi suhbat")
    created_at: Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc))
class Message(Base):
    __tablename__="messages"
    id: Mapped[str]=mapped_column(String(36),primary_key=True,default=uid)
    conversation_id: Mapped[str]=mapped_column(ForeignKey("conversations.id"),index=True)
    role: Mapped[str]=mapped_column(String(20)); content: Mapped[str]=mapped_column(Text)
    created_at: Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc))
class QuizAttempt(Base):
    __tablename__="quiz_attempts"
    id: Mapped[str]=mapped_column(String(36),primary_key=True,default=uid)
    user_id: Mapped[str]=mapped_column(ForeignKey("users.id"),index=True)
    subject: Mapped[str]=mapped_column(String(100)); score: Mapped[float]=mapped_column(Float)
    total: Mapped[int]=mapped_column(Integer)
