from fastapi import APIRouter, Request, Form

from app.deps import TemplatesDep
from app.data.adopters import get_adopters

router = APIRouter(prefix="/adopters")


@router.get("", name="adopters")
@router.get("/")
def fosters(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="adopters.html", context={"adopters": get_adopters()}
    )
