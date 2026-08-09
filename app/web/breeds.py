from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse

from app.deps import TemplatesDep
from app.data.breeds import (
    get_breed,
    get_breeds,
    create_breed,
    update_breed_by_id,
    delete_breed_by_id,
)

router = APIRouter(prefix="/breeds")


@router.get("", name="breeds")
@router.get("/")
def breeds(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="breeds.html", context={"breeds": get_breeds()}
    )


@router.get("/create")
def add_breed_page(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="add-breed.html", context={"form_data": {}}
    )


@router.post("/create")
def add_breed(
    request: Request, templates: TemplatesDep, breedname: str = Form(...)
):
    breedname = breedname.strip().title()

    form_data = {"breedname": breedname}

    if not breedname:
        return templates.TemplateResponse(
            request=request,
            name="add-breed.html",
            context={
                "error": "The breedName field must be filled out.",
                "form_data": form_data,
            },
            status_code=400,
        )

    breed_id = create_breed(form_data["breedname"])

    if breed_id:
        return RedirectResponse(
            url="/breeds",
            status_code=303,
        )

    return templates.TemplateResponse(
        request=request,
        name="add-breed.html",
        context={
            "error": "An error occurred when creating a new breed.",
            "form_data": form_data,
        },
        status_code=400,
    )


@router.get("/update")
def update_breed_page(
    request: Request, templates: TemplatesDep, update_breed_id: int
):
    breed = get_breed(update_breed_id)

    if breed is None:
        return templates.TemplateResponse(
            request=request,
            name="breeds.html",
            context={
                "breeds": get_breeds(),
                "error": f"Breed with breedID {update_breed_id} not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="update-breed.html",
        context={
            "form_data": {
                "breedID": breed["breedID"],
                "breedName": breed["breedName"],
            }
        },
    )


@router.post("/update")
def update_breed(
    request: Request,
    templates: TemplatesDep,
    breed_id: int = Form(...),
    breed_name: str = Form(...),
):
    breed_name = breed_name.strip().title()
    form_data = {"breedID": breed_id, "breedName": breed_name}

    if not breed_name:
        return templates.TemplateResponse(
            request=request,
            name="update-breed.html",
            context={
                "error": "The breedName field must be filled out.",
                "form_data": form_data,
            },
            status_code=400,
        )

    if not update_breed_by_id(form_data):
        return templates.TemplateResponse(
            request=request,
            name="update-breed.html",
            context={
                "error": "An error occurred when attempting to update the " +
                "selected breed.",
                "form_data": form_data,
            },
            status_code=400,
        )

    return RedirectResponse(
        url="/breeds",
        status_code=303,
    )


@router.post("/delete")
def delete_breed(
    request: Request, templates: TemplatesDep, delete_breed_id: int = Form(...)
):
    entries_deleted = delete_breed_by_id(delete_breed_id)

    if entries_deleted:
        return RedirectResponse(
            url="/breeds",
            status_code=303,
        )

    return templates.TemplateResponse(
        request=request,
        name="breeds.html",
        context={
            "breeds": get_breeds(),
            "error": f"Failed to delete breed with breedID {delete_breed_id}",
        },
        status_code=409,
    )
