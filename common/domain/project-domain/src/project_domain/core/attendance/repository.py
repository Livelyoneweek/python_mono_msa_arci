from abc import ABC, abstractmethod
from typing import Optional, List

from project_domain.core.attendance.attendance import Attendance


class AbstractAttendanceRepository(ABC):
    @abstractmethod
    def save(self, attendance: Attendance) -> Attendance:
        raise NotImplementedError

    @abstractmethod
    def find_by_id(self, attendance_id: int) -> Optional[Attendance]:
        raise NotImplementedError

    @abstractmethod
    def find_by_user_id(self, user_id: int) -> List[Attendance]:
        raise NotImplementedError
