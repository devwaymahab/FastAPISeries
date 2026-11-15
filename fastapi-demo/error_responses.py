
from fastapi.responses import JSONResponse


def create_error_response(
    status_code: int,
    error_code: str,
    message: str,
    path: str
):

    return JSONResponse(
        status_code=status_code,
        content={
            "success": False,
            "error_code": error_code,
            "message": message,
            "path": path
        }
    )