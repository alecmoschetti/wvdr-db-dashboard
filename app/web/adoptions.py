from fastapi import APIRouter, Request, Form

from app.deps import TemplatesDep
from app.data.adoptions import get_adoptions

router = APIRouter(prefix="/adoptions")


@router.get("", name="adoptions")
@router.get("/")
def fosters(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="adoptions.html",
        context={"adoptions": get_adoptions()},
    )
