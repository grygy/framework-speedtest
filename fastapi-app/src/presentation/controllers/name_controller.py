from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from domain.models.name_model import CreateNameRequest, NameResponse, CreateNameResponse
from domain.services.name_service import NameService

class NameController:
    def __init__(self):
        pass

    async def create_name(self, name_data: CreateNameRequest, db: AsyncSession) -> CreateNameResponse:
        """Create a new name record"""
        try:
            name_service = NameService(db)
            result = await name_service.create_name(name_data)
            return result
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

    async def get_name(self, name_id: int, db: AsyncSession) -> NameResponse:
        """Get a name record by ID"""
        try:
            name_service = NameService(db)
            result = await name_service.get_name_by_id(name_id)
            if result is None:
                raise HTTPException(status_code=404, detail="Name not found")
            return result
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

    async def get_all_names(self, db: AsyncSession) -> List[NameResponse]:
        """Get all name records"""
        try:
            name_service = NameService(db)
            result = await name_service.get_all_names()
            return result
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

    async def delete_name(self, name_id: int, db: AsyncSession) -> dict:
        """Delete a name record by ID"""
        try:
            name_service = NameService(db)
            deleted = await name_service.delete_name(name_id)
            if not deleted:
                raise HTTPException(status_code=404, detail="Name not found")
            return {"message": "Name deleted successfully"}
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
