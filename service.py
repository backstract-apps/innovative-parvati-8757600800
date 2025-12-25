from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_violation_payments_payment_id(db: Session, payment_id: int):

    query = db.query(models.ViolationPayments)
    query = query.filter(and_(models.ViolationPayments.payment_id == payment_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        violation_payments_deleted = record_to_delete.to_dict()
    else:
        violation_payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"violation_payments_deleted": violation_payments_deleted},
    }
    return res


async def delete_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_violation_payments(db: Session):

    query = db.query(models.ViolationPayments)

    violation_payments_all = query.all()
    violation_payments_all = (
        [new_data.to_dict() for new_data in violation_payments_all]
        if violation_payments_all
        else violation_payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"violation_payments_all": violation_payments_all},
    }
    return res


async def put_violation_payments_payment_id(
    db: Session, raw_data: schemas.PutViolationPaymentsPaymentId
):
    payment_id: int = raw_data.payment_id
    violation_id: int = raw_data.violation_id

    query = db.query(models.ViolationPayments)
    query = query.filter(and_(models.ViolationPayments.payment_id == payment_id))
    violation_payments_edited_record = query.first()

    if violation_payments_edited_record:
        for key, value in {
            "payment_id": payment_id,
            "violation_id": violation_id,
        }.items():
            setattr(violation_payments_edited_record, key, value)

        db.commit()

        # db.refresh(violation_payments_edited_record)

        violation_payments_edited_record = (
            violation_payments_edited_record.to_dict()
            if hasattr(violation_payments_edited_record, "to_dict")
            else vars(violation_payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"violation_payments_edited_record": violation_payments_edited_record},
    }
    return res


async def get_violation_payments_payment_id(db: Session, payment_id: int):

    query = db.query(models.ViolationPayments)
    query = query.filter(and_(models.ViolationPayments.payment_id == payment_id))

    violation_payments_one = query.first()

    violation_payments_one = (
        (
            violation_payments_one.to_dict()
            if hasattr(violation_payments_one, "to_dict")
            else vars(violation_payments_one)
        )
        if violation_payments_one
        else violation_payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"violation_payments_one": violation_payments_one},
    }
    return res


async def get_violations_id(db: Session, id: int):

    query = db.query(models.Violations)
    query = query.filter(and_(models.Violations.id == id))

    violations_one = query.first()

    violations_one = (
        (
            violations_one.to_dict()
            if hasattr(violations_one, "to_dict")
            else vars(violations_one)
        )
        if violations_one
        else violations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"violations_one": violations_one},
    }
    return res


async def post_violations(db: Session, raw_data: schemas.PostViolations):
    vehicle_id: int = raw_data.vehicle_id
    chalan_number: str = raw_data.chalan_number
    fine_amount: float = raw_data.fine_amount
    status: str = raw_data.status
    issue_date_dt: str = convert_to_datetime(raw_data.issue_date_dt)

    record_to_be_added = {
        "status": status,
        "vehicle_id": vehicle_id,
        "fine_amount": fine_amount,
        "chalan_number": chalan_number,
        "issue_date_dt": issue_date_dt,
    }
    new_violations = models.Violations(**record_to_be_added)
    db.add(new_violations)
    db.commit()
    # db.refresh(new_violations)
    violations_inserted_record = new_violations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"violations_inserted_record": violations_inserted_record},
    }
    return res


async def get_violations(db: Session):

    query = db.query(models.Violations)

    violations_all = query.all()
    violations_all = (
        [new_data.to_dict() for new_data in violations_all]
        if violations_all
        else violations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"violations_all": violations_all},
    }
    return res


async def delete_violations_id(db: Session, id: int):

    query = db.query(models.Violations)
    query = query.filter(and_(models.Violations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        violations_deleted = record_to_delete.to_dict()
    else:
        violations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"violations_deleted": violations_deleted},
    }
    return res


async def get_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    owner_user_id: int = raw_data.owner_user_id
    registration_number: str = raw_data.registration_number
    make_model: str = raw_data.make_model
    is_active: int = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "is_active": is_active,
        "make_model": make_model,
        "created_at_dt": created_at_dt,
        "owner_user_id": owner_user_id,
        "registration_number": registration_number,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    # db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    owner_user_id: int = raw_data.owner_user_id
    registration_number: str = raw_data.registration_number
    make_model: str = raw_data.make_model
    is_active: int = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "make_model": make_model,
            "created_at_dt": created_at_dt,
            "owner_user_id": owner_user_id,
            "registration_number": registration_number,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()

        # db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def post_payments(db: Session, raw_data: schemas.PostPayments):
    payer_user_id: int = raw_data.payer_user_id
    transaction_ref: str = raw_data.transaction_ref
    amount_paid: float = raw_data.amount_paid
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "amount_paid": amount_paid,
        "created_at_dt": created_at_dt,
        "payer_user_id": payer_user_id,
        "transaction_ref": transaction_ref,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    # db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_payments_id(db: Session, raw_data: schemas.PutPaymentsId):
    id: int = raw_data.id
    payer_user_id: int = raw_data.payer_user_id
    transaction_ref: str = raw_data.transaction_ref
    amount_paid: float = raw_data.amount_paid
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "amount_paid": amount_paid,
            "created_at_dt": created_at_dt,
            "payer_user_id": payer_user_id,
            "transaction_ref": transaction_ref,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()

        # db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    license_number: str = raw_data.license_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "license_number": license_number,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    license_number: str = raw_data.license_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "license_number": license_number,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_payments(db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def post_violation_payments(db: Session, raw_data: schemas.PostViolationPayments):
    payment_id: int = raw_data.payment_id
    violation_id: int = raw_data.violation_id

    record_to_be_added = {"payment_id": payment_id, "violation_id": violation_id}
    new_violation_payments = models.ViolationPayments(**record_to_be_added)
    db.add(new_violation_payments)
    db.commit()
    # db.refresh(new_violation_payments)
    violation_payments_inserted_record = new_violation_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "violation_payments_inserted_record": violation_payments_inserted_record
        },
    }
    return res


async def put_violations_id(db: Session, raw_data: schemas.PutViolationsId):
    id: int = raw_data.id
    vehicle_id: int = raw_data.vehicle_id
    chalan_number: str = raw_data.chalan_number
    fine_amount: float = raw_data.fine_amount
    status: str = raw_data.status
    issue_date_dt: str = convert_to_datetime(raw_data.issue_date_dt)

    query = db.query(models.Violations)
    query = query.filter(and_(models.Violations.id == id))
    violations_edited_record = query.first()

    if violations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "vehicle_id": vehicle_id,
            "fine_amount": fine_amount,
            "chalan_number": chalan_number,
            "issue_date_dt": issue_date_dt,
        }.items():
            setattr(violations_edited_record, key, value)

        db.commit()

        # db.refresh(violations_edited_record)

        violations_edited_record = (
            violations_edited_record.to_dict()
            if hasattr(violations_edited_record, "to_dict")
            else vars(violations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"violations_edited_record": violations_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
