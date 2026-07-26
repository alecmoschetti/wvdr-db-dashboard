from fastapi import APIRouter, Request

from app.deps import TemplatesDep
from app.data.dogs import get_dogs

router = APIRouter(prefix="/dogs")


@router.get("", name="dogs")
@router.get("/")
def dogs(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="dogs.html", context={"dogs": get_dogs()}
    )
