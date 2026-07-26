from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse

from app.deps import TemplatesDep
from app.data.people import get_people, delete_person

router = APIRouter(prefix="/people")


@router.get("", name="people")
@router.get("/")
def people(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="people.html", context={"people": get_people()}
    )


@router.get("/create", name="create")
def add_person_page(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(request=request, name="add-person.html")


@router.post("/delete")
def delete_person_by_id(
    request: Request,
    templates: TemplatesDep,
    delete_person_id: int = Form(...),
):
    entries_deleted = delete_person(delete_person_id)

    if entries_deleted == 0:
        return templates.TemplateResponse(
            request=request,
            name="people.html",
            context={
                "people": get_people(),
                "error": "Could not delete person with personID "
                f"{delete_person_id}.",
            },
            status_code=409,
        )

    return templates.TemplateResponse(
        request=request,
        name="people.html",
        context={
            "people": get_people(),
            "success": "Successfully deleted person with personID "
            f"{delete_person_id}.",
        },
        status_code=303,
    )
