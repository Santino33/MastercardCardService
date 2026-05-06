from sqlalchemy import Column, Date, Integer, String

from app.database import Base


class MastercardCard(Base):
    __tablename__ = "mastercard_cards"

    id = Column(Integer, primary_key=True, index=True)
    card_number = Column(String(19), nullable=False)
    user_id = Column(String(64), nullable=False, index=True)
    security_code = Column(String(4), nullable=False)
    expiration_date = Column(Date, nullable=False)
    status = Column(String(20), nullable=False)
