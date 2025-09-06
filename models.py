from sqlalchemy import Column, String, Integer, Enum
from sqlalchemy.orm import validates
from database import Base
import enum


class StatusEnum(enum.Enum):
    new = "new"
    approved = "approved"
    rejected = "rejected"


class Application(Base):
    __tablename__ = 'applications'

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(30))
    last_name = Column(String(30))
    middle_name = Column(String(30))
    credit = Column(Integer)
    phone = Column(Integer)
    status = Column(Enum(StatusEnum), nullable=False, default=StatusEnum.new)

    @validates('credit')
    def validate_credit(self, key, value):
        if value > 100000:
            self.status = StatusEnum.rejected
        else:
            self.status = StatusEnum.new
        return value

