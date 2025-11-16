from typing import Optional, List
from sqlalchemy.orm import Session

from project_domain.core.attendance.attendance import Attendance as CoreAttendance
from project_domain.core.attendance.repository import AbstractAttendanceRepository
from project_domain.infra.db.models_sqlalchemy.attendance import Attendance as OrmAttendance


class AttendanceRepositoryImpl(AbstractAttendanceRepository):
    def __init__(self, session: Session):
        self.session = session

    def _to_core(self, orm_attendance: OrmAttendance) -> CoreAttendance:
        return CoreAttendance(
            id=orm_attendance.id,
            user_id=orm_attendance.user_id,
            check_in_time=orm_attendance.check_in_time,
            check_out_time=orm_attendance.check_out_time,
            created_at=orm_attendance.created_at,
            updated_at=orm_attendance.updated_at,
        )

    def save(self, attendance: CoreAttendance) -> CoreAttendance:
        orm_attendance = self.session.query(OrmAttendance).filter_by(id=attendance.id).first()
        if orm_attendance is None:
            orm_attendance = OrmAttendance(
                user_id=attendance.user_id,
                check_in_time=attendance.check_in_time,
                check_out_time=attendance.check_out_time,
            )
            self.session.add(orm_attendance)
        else:
            orm_attendance.check_in_time = attendance.check_in_time
            orm_attendance.check_out_time = attendance.check_out_time

        self.session.commit()
        self.session.refresh(orm_attendance)
        return self._to_core(orm_attendance)

    def find_by_id(self, attendance_id: int) -> Optional[CoreAttendance]:
        orm_attendance = self.session.query(OrmAttendance).filter_by(id=attendance_id).first()
        if orm_attendance:
            return self._to_core(orm_attendance)
        return None

    def find_by_user_id(self, user_id: int) -> List[CoreAttendance]:
        orm_attendances = self.session.query(OrmAttendance).filter_by(user_id=user_id).all()
        return [self._to_core(att) for att in orm_attendances]
