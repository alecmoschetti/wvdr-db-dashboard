from fastapi import APIRouter, Request, Form
from datetime import date

from app.deps import TemplatesDep
from app.data.fosterdogs import (
    get_fosterdogs,
    get_fosterable_dogs,
    create_fosterdog,
    return_dog
)
from app.data.fosters import get_fosters

router = APIRouter(prefix="/fosterdogs")


@router.get("", name="fosterdogs")
@router.get("/")
def fosters(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="dogs-in-foster.html",
        context={"fosterdogs": get_fosterdogs()},
    )


@router.get("/create")
def add_fosterdogs_page(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="add-fosterdog.html",
        context={
            "fosterable_dogs": get_fosterable_dogs(),
            "fosters": get_fosters(),
            "today": date.today(),
        },
    )


@router.post("/create")
def add_fosterdog_submit(
    request: Request,
    templates: TemplatesDep,
    create_fosterdog_dog_id: int = Form(...),
    create_fosterdog_foster_id: int = Form(...),
    create_fosterdog_startDate: date = Form(...),
):
    form_data = {
        "dogID": create_fosterdog_dog_id,
        "fosterID": create_fosterdog_foster_id,
        "startDate": create_fosterdog_startDate,
    }

    new_foster_id = create_fosterdog(form_data)

    if new_foster_id is not None:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fosterdogs": get_fosterdogs(),
                "success": "Successfully assigned dog with dogID "
                + f"{create_fosterdog_dog_id} to foster home with fosterID "
                + f"{create_fosterdog_foster_id}",
            },
            status_code=200,
        )

    return templates.TemplateResponse(
        request=request,
        name="add-fosterdog.html",
        context={
            "fosterable_dogs": get_fosterable_dogs(),
            "fosters": get_fosters(),
            "today": date.today(),
            "error": "An error occured when attempting to add the dog to the "
            + "foster home.",
        },
        status_code=400,
    )
