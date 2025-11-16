from dataclasses import dataclass
import datetime


@dataclass
class Attendance:
    id: int
    user_id: int
    check_in_time: datetime.datetime
    check_out_time: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
