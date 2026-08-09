import datetime

from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse

from app.deps import TemplatesDep
from app.data.breeds import get_breeds
from app.data.dogs import (
    get_dog,
    get_dogs,
    create_dog,
    update_dog_by_id,
    delete_dog_by_id,
)

TODAY = datetime.date.today()

router = APIRouter(prefix="/dogs")


def clean_dog_form(form: dict) -> dict:
    for key, val in form.items():
        if key == "dogName":
            form[key] = val.strip().capitalize()
        elif key == "secondaryBreedID" and val == "":
            form[key] = None

    return form


def validate_dog_dob(dob: str) -> str | None:
    if datetime.date.strptime(dob, "%Y-%m-%d") > TODAY:
        return "Dog's date of birth cannot be after the current date."
    return None


@router.get("", name="dogs")
@router.get("/")
def dogs(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="dogs.html", context={"dogs": get_dogs()}
    )


@router.get("/create")
def add_dog_page(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="add-dog.html",
        context={"form_data": {}, "today": TODAY, "breeds": get_breeds()},
    )


@router.post("/create")
def add_dog(
    request: Request,
    templates: TemplatesDep,
    dogName: str = Form(...),
    gender: str = Form(...),
    dateOfBirth: str = Form(...),
    primaryBreedID: int = Form(...),
    secondaryBreedID: int | None = Form(None),
):

    dog = clean_dog_form(
        {
            "dogName": dogName,
            "gender": gender,
            "dateOfBirth": dateOfBirth,
            "primaryBreedID": primaryBreedID,
            "secondaryBreedID": secondaryBreedID,
        }
    )

    if primaryBreedID == secondaryBreedID:
        return templates.TemplateResponse(
            request=request,
            name="add-dog.html",
            context={
                "error": "Primary and secondary breed cannot be the same.",
                "form_data": dog,
                "today": TODAY,
                "breeds": get_breeds(),
            },
            status_code=400,
        )
    dob_error = validate_dog_dob(dog["dateOfBirth"])

    if dob_error:
        return templates.TemplateResponse(
            request=request,
            name="add-dog.html",
            context={
                "error": dob_error,
                "form_data": dog,
                "today": TODAY,
                "breeds": get_breeds(),
            },
            status_code=400,
        )

    dog_id = create_dog(dog)

    if dog_id:
        return RedirectResponse(
            url="/dogs",
            status_code=303,
        )

    return templates.TemplateResponse(
        request=request,
        name="add-dog.html",
        context={
            "error": "An error occurred when attempting to create a new dog.",
            "form_data": dog,
            "today": TODAY,
            "breeds": get_breeds(),
        },
        status_code=400,
    )


@router.get("/update")
def update_dog_page(
    request: Request, templates: TemplatesDep, update_dog_id: int
):
    dog = get_dog(update_dog_id)

    if dog is None:
        return templates.TemplateResponse(
            request=request,
            name="dogs.html",
            context={
                "dogs": get_dogs(),
                "error": f"Dog with dogID {update_dog_id} was not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="update-dog.html",
        context={"form_data": dog, "today": TODAY, "breeds": get_breeds()},
    )


@router.post("/update")
def update_dog(
    request: Request,
    templates: TemplatesDep,
    dog_id: int = Form(...),
    dogName: str = Form(...),
    gender: str = Form(...),
    dateOfBirth: str = Form(...),
    primaryBreedID: int = Form(...),
    secondaryBreedID: int | None = Form(None),
):

    dog = clean_dog_form(
        {
            "dogID": dog_id,
            "dogName": dogName,
            "gender": gender,
            "dateOfBirth": dateOfBirth,
            "primaryBreedID": primaryBreedID,
            "secondaryBreedID": secondaryBreedID,
        }
    )

    if primaryBreedID == secondaryBreedID:
        return templates.TemplateResponse(
            request=request,
            name="update-dog.html",
            context={
                "error": "Primary and secondary breed cannot be the same.",
                "form_data": dog,
                "today": TODAY,
                "breeds": get_breeds(),
            },
            status_code=400,
        )

    dob_error = validate_dog_dob(dateOfBirth)

    if dob_error:
        return templates.TemplateResponse(
            request=request,
            name="update-dog.html",
            context={
                "error": dob_error,
                "form_data": dog,
                "breeds": get_breeds(),
                "today": TODAY,
            },
            status_code=400,
        )

    if not update_dog_by_id(dog_id, dog):
        return templates.TemplateResponse(
            request=request,
            name="update-dog.html",
            context={
                "error": "An error occurred when attempting to update the "
                + "selected dog.",
                "form_data": dog,
                "breeds": get_breeds(),
                "today": TODAY,
            },
            status_code=400,
        )

    return RedirectResponse(
        url="/dogs",
        status_code=303,
    )


@router.post("/delete")
def delete_dog(
    request: Request, templates: TemplatesDep, delete_dog_id: int = Form(...)
):
    entries_deleted = delete_dog_by_id(delete_dog_id)

    if entries_deleted:
        return RedirectResponse(
            url="/dogs",
            status_code=303,
        )

    return templates.TemplateResponse(
        request=request,
        name="dogs.html",
        context={
            "dogs": get_dogs(),
            "error": f"Failed to delete dog with dogID {delete_dog_id}",
        },
        status_code=409,
    )
