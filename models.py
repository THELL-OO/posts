from sqlalchemy import Column, Integer, Boolean, String, TIMESTAMP, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from database import Base, engine


class Posts(Base):
  __tablename__ = 'posts'

  id = Column(Integer, primary_key=True, nullable=False)
  title = Column(String, nullable=False)
  content = Column(String, nullable=False)
  published = Column(Boolean, server_default="true")
  created_at = Column(TIMESTAMP(timezone=True),  nullable=False, server_default=func.now())
  owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
  owner = relationship("Users")


class Users(Base):
  __tablename__ = 'users'

  id = Column(Integer, primary_key=True, nullable=False)
  email = Column(String, nullable=False, unique=True)
  password = Column(String, nullable=False)
  created_at = Column(TIMESTAMP(timezone=True),  nullable=False, server_default=func.now())


class Votes(Base):
  __tablename__ = 'votes'

  post_id = Column(Integer, ForeignKey("posts.id", ondelete="CASCADE"), primary_key=True)
  user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)



# Base.metadata.create_all(bind=engine)


