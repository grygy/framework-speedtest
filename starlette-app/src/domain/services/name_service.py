import sys
from pathlib import Path
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List

# Add the src directory to Python path
src_path = Path(__file__).parent.parent.parent
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from domain.models.name_model import CreateNameRequest, NameResponse, CreateNameResponse
from database.repositories.name_repository import NameRepository
from database.models import Name

class NameService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.name_repository = NameRepository(db)

    async def create_name(self, name_data: CreateNameRequest) -> CreateNameResponse:
        """Create a new name record"""
        # Convert Pydantic model to dict for SQLAlchemy
        name_dict = {
            "name": name_data.name,
            "birthdate": name_data.birthdate,
            "email": name_data.email,
            "age": name_data.age,
            "city": name_data.city,
            "country": name_data.country,
            "occupation": name_data.occupation,
            "phone": name_data.phone,
            "is_active": name_data.is_active,
        }
        
        db_name = await self.name_repository.create(name_dict)
        return CreateNameResponse(id=db_name.id)

    async def get_name_by_id(self, name_id: int) -> Optional[NameResponse]:
        """Get a name record by ID"""
        db_name = await self.name_repository.get_by_id(name_id)
        if db_name:
            return NameResponse.model_validate(db_name)
        return None

    async def get_all_names(self) -> List[NameResponse]:
        """Get all name records"""
        db_names = await self.name_repository.get_all()
        return [NameResponse.model_validate(db_name) for db_name in db_names]

    async def delete_name(self, name_id: int) -> bool:
        """Delete a name record by ID"""
        return await self.name_repository.delete_by_id(name_id)
