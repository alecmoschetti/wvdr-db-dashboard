from fastapi import APIRouter, Request, Form

from app.deps import TemplatesDep
from app.data.breeds import get_breeds, create_breed

router = APIRouter(prefix="/breeds")


@router.get("", name="breeds")
@router.get("/")
def breeds(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="breeds.html", context={"breeds": get_breeds()}
    )


@router.get("/create", name="create")
def add_breed_page(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="add-breed.html", context={"form_data": {}}
    )


@router.post("/create")
def add_breed(request: Request, templates: TemplatesDep, breedname: str = Form(...)):
    breedname = breedname.strip()

    form_data = {"breedname": breedname}

    if not breedname:
        return templates.TemplateResponse(
            request=request,
            name="add-breed.html",
            context={
                "error": "The breedname field must be filled out.",
                "form_data": form_data,
            },
            status_code=400,
        )

    breed_id = create_breed(form_data["breedname"].capitalize())

    if breed_id:
        return templates.TemplateResponse(
            request=request,
            name="breeds.html",
            context={
                "breeds": get_breeds(),
                "success": "Successfully added new breed.",
            },
            status_code=200,
        )

    return templates.TemplateResponse(
        request=request,
        name="add-breed.html",
        context={
            "error": "An error occurred when attempting to create a new breed.",
            "form_data": form_data,
        },
        status_code=400,
    )
