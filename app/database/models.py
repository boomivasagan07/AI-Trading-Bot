from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()


class Trade(Base):
    __tablename__ = "trades"

    id = Column(Integer, primary_key=True, index=True)

    symbol = Column(String)

    side = Column(String)

    entry = Column(Float)

    stop_loss = Column(Float)

    take_profit = Column(Float)

    lot = Column(Float)

    status = Column(String)

    opened_at = Column(DateTime, default=datetime.utcnow)