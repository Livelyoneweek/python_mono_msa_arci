from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class NewUser:
    username: str
    email: str

@dataclass
class User:
    id: int
    username: str
    email: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
