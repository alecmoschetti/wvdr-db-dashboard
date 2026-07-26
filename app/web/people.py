from fastapi import APIRouter, Request

from app.deps import TemplatesDep
from app.data.people import get_people

router = APIRouter(prefix="/people")


@router.get("", name="people")
@router.get("/")
def people(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="people.html", context={"people": get_people()}
    )
