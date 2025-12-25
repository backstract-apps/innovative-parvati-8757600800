from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    license_number = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Vehicles(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    owner_user_id = Column(Integer, primary_key=False )
    registration_number = Column(String, primary_key=False )
    make_model = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Violations(Base):
    __tablename__ = 'violations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    vehicle_id = Column(Integer, primary_key=False )
    chalan_number = Column(String, primary_key=False )
    fine_amount = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    issue_date_dt = Column(DateTime, primary_key=False )


class Payments(Base):
    __tablename__ = 'payments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    payer_user_id = Column(Integer, primary_key=False )
    transaction_ref = Column(String, primary_key=False )
    amount_paid = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class ViolationPayments(Base):
    __tablename__ = 'violation_payments'
    payment_id = Column(Integer, primary_key=True )
    violation_id = Column(Integer, primary_key=True )


