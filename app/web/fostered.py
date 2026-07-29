from fastapi import APIRouter, Request, Form
from datetime import date

from app.deps import TemplatesDep
from app.data.fostered import (
    get_dogs_in_foster,
    get_fosterable_dogs,
    create_fostered,
    return_dog,
    get_dog_in_foster,
    update_fostered,
)
from app.data.fosters import get_fosters

router = APIRouter(prefix="/fostered")


@router.get("", name="fostered")
@router.get("/")
def fosters(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="dogs-in-foster.html",
        context={"fostered": get_dogs_in_foster()},
    )


@router.get("/create")
def add_fostered_page(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="add-fostered.html",
        context={
            "fosterable_dogs": get_fosterable_dogs(),
            "fosters": get_fosters(),
            "today": date.today(),
        },
    )


@router.post("/create")
def add_fostered_submit(
    request: Request,
    templates: TemplatesDep,
    create_fostered_dog_id: int = Form(...),
    create_fostered_foster_id: int = Form(...),
    create_fostered_startDate: date = Form(...),
):
    form_data = {
        "dogID": create_fostered_dog_id,
        "fosterID": create_fostered_foster_id,
        "startDate": create_fostered_startDate,
    }

    new_foster_id = create_fostered(form_data)

    if new_foster_id is not None:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fostered": get_dogs_in_foster(),
                "success": "Successfully assigned dog with dogID "
                + f"{create_fostered_dog_id} to foster home with fosterID "
                + f"{create_fostered_foster_id}",
            },
            status_code=200,
        )

    return templates.TemplateResponse(
        request=request,
        name="add-fostered.html",
        context={
            "fosterable_dogs": get_fosterable_dogs(),
            "fosters": get_fosters(),
            "today": date.today(),
            "error": "An error occured when attempting to add the dog to the "
            + "foster home.",
        },
        status_code=400,
    )


@router.get("/return")
def navigate_return_page(
    request: Request, templates: TemplatesDep, return_fostered_id: int
):

    fostered = get_dog_in_foster(return_fostered_id)

    if fostered is None:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fostered": get_dogs_in_foster(),
                "error": "Foster home with fosterID "
                f"{return_fostered_id} was not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="return-fostered-dog.html",
        context={"form_data": fostered, "fostered_id": return_fostered_id},
        status_code=200,
    )


@router.post("/return")
def return_fostered_submit(
    request: Request,
    templates: TemplatesDep,
    return_fostered_id: int = Form(...),
    return_fostered_startDate: date = Form(...),
    return_fostered_endDate: date = Form(...),
    return_fostered_reasonEnded: str | None = Form(None),
):

    # Remove extra white spaces, set it to None if it ends up blank.
    cleaned_return_reason = (
        return_fostered_reasonEnded.strip() or None
        if return_fostered_reasonEnded
        else None
    )
    form_data = {
        "startDate": return_fostered_startDate,
        "endDate": return_fostered_endDate,
        "reasonEnded": cleaned_return_reason,
    }

    fostered = get_dog_in_foster(return_fostered_id)

    if fostered is None:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fostered": get_dogs_in_foster(),
                "error": "Foster home with fosteredID "
                f"{return_fostered_id} was not found.",
            },
            status_code=404,
        )

    fostered.update(form_data)

    if form_data.get("endDate") and form_data["endDate"] < form_data["startDate"]:

        return templates.TemplateResponse(
            request=request,
            name="return-fostered-dog.html",
            context={
                "form_data": fostered,
                "error": "Return date can't be before the adoption date.",
                "fostered_id": return_fostered_id,
            },
            status_code=400,
        )

    if cleaned_return_reason and form_data.get("endDate") is None:
        return templates.TemplateResponse(
            request=request,
            name="return-fostered-dog.html",
            context={
                "form_data": fostered,
                "error": "A return date is required to submit " + "a return reason.",
                "fostered_id": return_fostered_id,
            },
            status_code=400,
        )

    returned_foster = return_dog(return_fostered_id, form_data)

    if returned_foster is False:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fostered": get_dogs_in_foster(),
                "error": "Error returning dog from foster home with "
                + f"fosteredID {return_fostered_id}.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="dogs-in-foster.html",
        context={
            "fostered": get_dogs_in_foster(),
            "success": "Dog in foster home with fosteredID "
            + f"{return_fostered_id} successfully returned.",
        },
        status_code=200,
    )


@router.get("/update")
def get_dog_in_foster_by_id(
    request: Request,
    templates: TemplatesDep,
    update_fostered_id: int,
):
    fostered = get_dog_in_foster(update_fostered_id)

    if fostered is None:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fostered": get_dogs_in_foster(),
                "error": "Foster home with fosteredID "
                f"{update_fostered_id} was not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="edit-fostered.html",
        context={"form_data": fostered, "fostered_id": update_fostered_id},
    )


@router.post("/update")
def update_adoption_submit(
    request: Request,
    templates: TemplatesDep,
    update_fostered_id: int = Form(...),
    update_fostered_startDate: date = Form(...),
    update_fostered_endDate: date | None = Form(None),
    update_fostered_reasonEnded: str | None = Form(None),
):

    # Remove extra white spaces, set it to None if it ends up blank.
    cleaned_return_reason = (
        update_fostered_reasonEnded.strip() or None
        if update_fostered_reasonEnded
        else None
    )
    form_data = {
        "startDate": update_fostered_startDate,
        "endDate": update_fostered_endDate,
        "reasonEnded": cleaned_return_reason,
    }

    fostered = get_dog_in_foster(update_fostered_id)

    if fostered is None:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fostered": get_dogs_in_foster(),
                "error": "Foster home with fosteredID "
                f"{update_fostered_id} was not found.",
            },
            status_code=404,
        )

    fostered.update(form_data)

    if form_data.get("endDate") and form_data["endDate"] < form_data["startDate"]:

        return templates.TemplateResponse(
            request=request,
            name="edit-fostered.html",
            context={
                "form_data": fostered,
                "error": "Return date can't be before the fostering date.",
                "fostered_id": update_fostered_id,
            },
            status_code=400,
        )

    if cleaned_return_reason and form_data.get("endDate") is None:
        return templates.TemplateResponse(
            request=request,
            name="edit-fostered.html",
            context={
                "form_data": fostered,
                "error": "A return date is required to submit " + "a return reason.",
                "fostered_id": update_fostered_id,
            },
            status_code=400,
        )

    edited_fostered = update_fostered(update_fostered_id, form_data)

    if edited_fostered is False:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fostered": get_dogs_in_foster(),
                "error": "Error updating active foster home with fosteredID "
                f"{update_fostered_id}.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="dogs-in-foster.html",
        context={
            "fostered": get_dogs_in_foster(),
            "success": "Successfully modified foster home with fosteredID "
            f"{update_fostered_id}.",
        },
        status_code=200,
    )
