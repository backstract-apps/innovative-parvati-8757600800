from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    license_number: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    license_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    owner_user_id: Optional[int]=None
    registration_number: Optional[str]=None
    make_model: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadVehicles(BaseModel):
    owner_user_id: Optional[int]=None
    registration_number: Optional[str]=None
    make_model: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Violations(BaseModel):
    vehicle_id: Optional[int]=None
    chalan_number: Optional[str]=None
    fine_amount: Optional[float]=None
    status: Optional[str]=None
    issue_date_dt: Optional[Any]=None


class ReadViolations(BaseModel):
    vehicle_id: Optional[int]=None
    chalan_number: Optional[str]=None
    fine_amount: Optional[float]=None
    status: Optional[str]=None
    issue_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    payer_user_id: Optional[int]=None
    transaction_ref: Optional[str]=None
    amount_paid: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    payer_user_id: Optional[int]=None
    transaction_ref: Optional[str]=None
    amount_paid: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ViolationPayments(BaseModel):
    payment_id: int
    violation_id: int


class ReadViolationPayments(BaseModel):
    payment_id: int
    violation_id: int
    class Config:
        from_attributes = True




class PutViolationPaymentsPaymentId(BaseModel):
    payment_id: int = Field(...)
    violation_id: int = Field(...)

    class Config:
        from_attributes = True



class PostViolations(BaseModel):
    vehicle_id: Optional[int]=None
    chalan_number: Optional[str]=None
    fine_amount: Optional[Any]=None
    status: Optional[str]=None
    issue_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    owner_user_id: Optional[int]=None
    registration_number: Optional[str]=None
    make_model: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: int = Field(...)
    owner_user_id: Optional[int]=None
    registration_number: Optional[str]=None
    make_model: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    payer_user_id: Optional[int]=None
    transaction_ref: Optional[str]=None
    amount_paid: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: int = Field(...)
    payer_user_id: Optional[int]=None
    transaction_ref: Optional[str]=None
    amount_paid: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    license_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    license_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostViolationPayments(BaseModel):
    payment_id: int = Field(...)
    violation_id: int = Field(...)

    class Config:
        from_attributes = True



class PutViolationsId(BaseModel):
    id: int = Field(...)
    vehicle_id: Optional[int]=None
    chalan_number: Optional[str]=None
    fine_amount: Optional[Any]=None
    status: Optional[str]=None
    issue_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteViolationPaymentsPaymentIdQueryParams(BaseModel):
    """Query parameter validation for delete_violation_payments_payment_id"""
    payment_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetViolationPaymentsPaymentIdQueryParams(BaseModel):
    """Query parameter validation for get_violation_payments_payment_id"""
    payment_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetViolationsIdQueryParams(BaseModel):
    """Query parameter validation for get_violations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteViolationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_violations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
