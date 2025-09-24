from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    full_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None
    phone_number: Optional[str]=None


class ReadUsers(BaseModel):
    full_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None
    phone_number: Optional[str]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None
    phone_number: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    full_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None
    phone_number: Optional[str]=None

    class Config:
        from_attributes = True

