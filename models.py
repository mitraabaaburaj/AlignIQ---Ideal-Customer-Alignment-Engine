from sqlalchemy import Column, Integer, String, Float, Date
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Lead(Base):
    __tablename__ = "leads"
    id = Column(Integer, primary_key=True, autoincrement=True)
    lead_id = Column(String, unique=True, nullable=False)
    company_size = Column(String)
    industry = Column(String)
    region = Column(String)
    source = Column(String)
    date = Column(Date)

class Deal(Base):
    __tablename__ = "deals"
    id = Column(Integer, primary_key=True, autoincrement=True)
    deal_id = Column(String, unique=True, nullable=False)
    company_size = Column(String)
    industry = Column(String)
    deal_value = Column(Float)
    segment = Column(String)
    close_date = Column(Date)
    rep = Column(String)

class Usage(Base):
    __tablename__ = "usage"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String)
    company_size = Column(String)
    industry = Column(String)
    feature_used = Column(String)
    session_count = Column(Integer)
    date = Column(Date)