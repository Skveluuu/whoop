"""Frontend routes for serving static content."""

from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse

from ..services import static_file_service

router = APIRouter()


@router.get("/", response_class=HTMLResponse)
async def serve_index():
    """Serve the main HTML page."""
    try:
        html_content = static_file_service.get_index_html()
        return HTMLResponse(content=html_content)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Frontend files not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to serve page: {str(e)}")
