from fastapi import APIRouter, Request, Form

from app.deps import TemplatesDep
from app.data.fosterdogs import get_fosterdogs

router = APIRouter(prefix="/fosterdogs")


@router.get("", name="fosterdogs")
@router.get("/")
def fosters(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="dogs-in-foster.html",
        context={"fosterdogs": get_fosterdogs()},
    )
