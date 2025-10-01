from starlette.routing import Route

from ..controllers.name_controller import NameController

# Initialize controller
name_controller = NameController()

# Define name-related routes
name_routes = [
    Route("/api/names", name_controller.create_name, methods=["POST"]),
    Route("/api/names/{name_id:int}", name_controller.get_name, methods=["GET"]),
    Route("/api/names", name_controller.get_all_names, methods=["GET"]),
    Route("/api/names/{name_id:int}", name_controller.delete_name, methods=["DELETE"]),
]

