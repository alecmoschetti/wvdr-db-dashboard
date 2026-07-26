from fastapi import APIRouter, Request

from app.deps import TemplatesDep
from app.data.breeds import get_breeds

router = APIRouter(prefix="/breeds")

@router.get("")
@router.get("/")
def breeds(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="breeds.html",
        context={"breeds": get_breeds()}
    )

