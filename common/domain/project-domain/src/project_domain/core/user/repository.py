from abc import ABC, abstractmethod
from typing import Optional

from project_domain.core.user.user import User, NewUser


class AbstractUserRepository(ABC):
    @abstractmethod
    def save(self, user: NewUser) -> User:
        """INSERT 전용"""
        raise NotImplementedError

    @abstractmethod
    def update(self, user: User) -> User:
        """UPDATE 전용"""
        raise NotImplementedError

    @abstractmethod
    def find_by_id(self, user_id: int) -> Optional[User]:
        raise NotImplementedError

    @abstractmethod
    def find_by_username(self, username: str) -> Optional[User]:
        raise NotImplementedError
