from fastapi import APIRouter, Request, Form

from app.deps import TemplatesDep
from app.data.fosters import get_fosters

router = APIRouter(prefix="/fosters")


@router.get("", name="fosters")
@router.get("/")
def fosters(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="fosters.html", context={"fosters": get_fosters()}
    )
