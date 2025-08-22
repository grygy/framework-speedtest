from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from typing import Optional, List
from ..models import Name

class NameRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, name_data: dict) -> Name:
        """Create a new name record"""
        try:
            db_name = Name(**name_data)
            self.db.add(db_name)
            await self.db.commit()
            await self.db.refresh(db_name)
            return db_name
        except SQLAlchemyError as e:
            await self.db.rollback()
            raise e

    async def get_by_id(self, name_id: int) -> Optional[Name]:
        """Get a name record by ID"""
        try:
            result = await self.db.execute(select(Name).where(Name.id == name_id))
            return result.scalar_one_or_none()
        except SQLAlchemyError as e:
            raise e

    async def get_all(self) -> List[Name]:
        """Get all name records"""
        try:
            result = await self.db.execute(select(Name))
            return result.scalars().all()
        except SQLAlchemyError as e:
            raise e

    async def delete_by_id(self, name_id: int) -> bool:
        """Delete a name record by ID"""
        try:
            result = await self.db.execute(select(Name).where(Name.id == name_id))
            db_name = result.scalar_one_or_none()
            if db_name:
                await self.db.delete(db_name)
                await self.db.commit()
                return True
            return False
        except SQLAlchemyError as e:
            await self.db.rollback()
            raise e
