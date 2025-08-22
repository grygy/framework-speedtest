from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from database.connection import get_db
from domain.models.name_model import CreateNameRequest, NameResponse, CreateNameResponse
from presentation.controllers.name_controller import NameController

router = APIRouter(prefix="/api", tags=["names"])
name_controller = NameController()

@router.post("/names", 
             response_model=CreateNameResponse, 
             status_code=status.HTTP_200_OK,
             summary="Create a new name",
             description="Create a new name record with validation")
async def create_name(
    name_data: CreateNameRequest, 
    db: AsyncSession = Depends(get_db)
) -> CreateNameResponse:
    """Create a new name record"""
    return await name_controller.create_name(name_data, db)

@router.get("/names/{name_id}", 
            response_model=NameResponse,
            summary="Get a name by ID", 
            description="Retrieve a specific name record by its ID")
async def get_name(
    name_id: int, 
    db: AsyncSession = Depends(get_db)
) -> NameResponse:
    """Get a name record by ID"""
    return await name_controller.get_name(name_id, db)

@router.get("/names", 
            response_model=List[NameResponse],
            summary="Get all names",
            description="Retrieve all name records")
async def get_all_names(
    db: AsyncSession = Depends(get_db)
) -> List[NameResponse]:
    """Get all name records"""
    return await name_controller.get_all_names(db)

@router.delete("/names/{name_id}",
               summary="Delete a name by ID",
               description="Delete a specific name record by its ID")
async def delete_name(
    name_id: int,
    db: AsyncSession = Depends(get_db)
) -> dict:
    """Delete a name record by ID"""
    return await name_controller.delete_name(name_id, db)
