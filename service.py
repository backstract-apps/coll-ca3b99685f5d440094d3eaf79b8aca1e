from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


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


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: str = raw_data.created_at
    phone_number: str = raw_data.phone_number

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "full_name": full_name,
            "created_at": created_at,
            "phone_number": phone_number,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: str = raw_data.created_at
    phone_number: str = raw_data.phone_number

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    get_record = query.first()

    get_record = (
        (get_record.to_dict() if hasattr(get_record, "to_dict") else vars(get_record))
        if get_record
        else get_record
    )

    existing_user: str = get_record["email"]

    if existing_user == email:

        raise HTTPException(status_code=401, detail="Email already exists.")

    res = {
        "status": 200,
        "message": "user created successfully.",
        "data": {
            "get_record": get_record,
            "users_inserted_record": "users_inserted_record",
        },
    }
    return res
