import json
import sys
from pathlib import Path

from pydantic import ValidationError
from starlette.responses import JSONResponse

# Add the src directory to Python path
src_path = Path(__file__).parent.parent.parent
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

# Import local modules
from database.connection import async_session_maker
from domain.models.name_model import (CreateNameRequest, CreateNameResponse,
                                      NameResponse)
from domain.services.name_service import NameService


class NameController:
    def __init__(self):
        pass

    async def create_name(self, request):
        """Create a new name record"""
        try:
            # Parse JSON from request
            body = await request.body()
            data = json.loads(body)
            
            # Validate data with Pydantic model
            name_data = CreateNameRequest(**data)
            
            # Get database session
            async with async_session_maker() as db:
                try:
                    name_service = NameService(db)
                    result = await name_service.create_name(name_data)
                    
                    return JSONResponse(
                        content=result.model_dump(),
                        status_code=200
                    )
                except Exception as e:
                    await db.rollback()
                    return JSONResponse(
                        content={"detail": f"Database error: {str(e)}"},
                        status_code=500
                    )
                    
        except json.JSONDecodeError:
            return JSONResponse(
                content={"detail": "Invalid JSON"},
                status_code=400
            )
        except ValidationError as e:
            return JSONResponse(
                content={"detail": f"Validation error: {e}"},
                status_code=422
            )
        except Exception as e:
            return JSONResponse(
                content={"detail": f"Internal server error: {str(e)}"},
                status_code=500
            )

    async def get_name(self, request):
        """Get a name record by ID"""
        try:
            # Extract ID from path parameters
            name_id = int(request.path_params["name_id"])
            
            # Get database session
            async with async_session_maker() as db:
                try:
                    name_service = NameService(db)
                    result = await name_service.get_name_by_id(name_id)
                    
                    if result is None:
                        return JSONResponse(
                            content={"detail": "Name not found"},
                            status_code=404
                        )
                        
                    return JSONResponse(
                        content=result.model_dump(),
                        status_code=200
                    )
                except Exception as e:
                    return JSONResponse(
                        content={"detail": f"Database error: {str(e)}"},
                        status_code=500
                    )
                    
        except ValueError:
            return JSONResponse(
                content={"detail": "Invalid name ID"},
                status_code=400
            )
        except Exception as e:
            return JSONResponse(
                content={"detail": f"Internal server error: {str(e)}"},
                status_code=500
            )

    async def get_all_names(self, request):
        """Get all name records"""
        try:
            # Get database session
            async with async_session_maker() as db:
                try:
                    name_service = NameService(db)
                    result = await name_service.get_all_names()
                    
                    return JSONResponse(
                        content=[name.model_dump() for name in result],
                        status_code=200
                    )
                except Exception as e:
                    return JSONResponse(
                        content={"detail": f"Database error: {str(e)}"},
                        status_code=500
                    )
                    
        except Exception as e:
            return JSONResponse(
                content={"detail": f"Internal server error: {str(e)}"},
                status_code=500
            )

    async def delete_name(self, request):
        """Delete a name record by ID"""
        try:
            # Extract ID from path parameters
            name_id = int(request.path_params["name_id"])
            
            # Get database session
            async with async_session_maker() as db:
                try:
                    name_service = NameService(db)
                    deleted = await name_service.delete_name(name_id)
                    
                    if not deleted:
                        return JSONResponse(
                            content={"detail": "Name not found"},
                            status_code=404
                        )
                        
                    return JSONResponse(
                        content={"message": "Name deleted successfully"},
                        status_code=200
                    )
                except Exception as e:
                    await db.rollback()
                    return JSONResponse(
                        content={"detail": f"Database error: {str(e)}"},
                        status_code=500
                    )
                    
        except ValueError:
            return JSONResponse(
                content={"detail": "Invalid name ID"},
                status_code=400
            )
        except Exception as e:
            return JSONResponse(
                content={"detail": f"Internal server error: {str(e)}"},
                status_code=500
            )
