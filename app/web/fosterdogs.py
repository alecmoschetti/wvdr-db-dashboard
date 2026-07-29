from fastapi import APIRouter, Request, Form
from datetime import date

from app.deps import TemplatesDep
from app.data.fosterdogs import (
    get_fosterdogs,
    get_fosterable_dogs,
    create_fosterdog,
    return_dog,
    get_fosterdog,
    update_fosterdog,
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


@router.get("/return")
def navigate_return_page(
    request: Request, templates: TemplatesDep, return_fosterdog_id: int
):

    fosterdog = get_fosterdog(return_fosterdog_id)

    if fosterdog is None:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fosterdogs": get_fosterdogs(),
                "error": "Foster home with fosterID "
                f"{return_fosterdog_id} was not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="return-fostered-dog.html",
        context={"form_data": fosterdog, "fosterdog_id": return_fosterdog_id},
        status_code=200,
    )


@router.post("/return")
def return_fosterdog_submit(
    request: Request,
    templates: TemplatesDep,
    return_fosterdog_id: int = Form(...),
    return_fosterdog_startDate: date = Form(...),
    return_fosterdog_endDate: date = Form(...),
    return_fosterdog_reasonEnded: str | None = Form(None),
):

    # Remove extra white spaces, set it to None if it ends up blank.
    cleaned_return_reason = (
        return_fosterdog_reasonEnded.strip() or None
        if return_fosterdog_reasonEnded
        else None
    )
    form_data = {
        "startDate": return_fosterdog_startDate,
        "endDate": return_fosterdog_endDate,
        "reasonEnded": cleaned_return_reason,
    }

    fosterdog = get_fosterdog(return_fosterdog_id)

    if fosterdog is None:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fosterdogs": get_fosterdogs(),
                "error": "Foster home with fosterDogID "
                f"{return_fosterdog_id} was not found.",
            },
            status_code=404,
        )

    fosterdog.update(form_data)

    if (
        form_data.get("endDate")
        and form_data["endDate"] < form_data["startDate"]
    ):

        return templates.TemplateResponse(
            request=request,
            name="return-fostered-dog.html",
            context={
                "form_data": fosterdog,
                "error": "Return date can't be before the adoption date.",
                "fosterdog_id": return_fosterdog_id,
            },
            status_code=400,
        )

    if cleaned_return_reason and form_data.get("endDate") is None:
        return templates.TemplateResponse(
            request=request,
            name="return-fostered-dog.html",
            context={
                "form_data": fosterdog,
                "error": "A return date is required to submit "
                + "a return reason.",
                "fosterdog_id": return_fosterdog_id,
            },
            status_code=400,
        )

    returned_foster = return_dog(return_fosterdog_id, form_data)

    if returned_foster is False:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fosterdogs": get_fosterdogs(),
                "error": "Error returning dog from foster home with "
                + f"fosterDogID {return_fosterdog_id}.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="dogs-in-foster.html",
        context={
            "fosterdogs": get_fosterdogs(),
            "success": "Dog in foster home with fosterDogID "
            + f"{return_fosterdog_id} successfully returned.",
        },
        status_code=200,
    )


@router.get("/update")
def get_fosterdog_by_id(
    request: Request,
    templates: TemplatesDep,
    update_fosterdog_id: int,
):
    fosterdog = get_fosterdog(update_fosterdog_id)

    if fosterdog is None:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fosterdogs": get_fosterdogs(),
                "error": "Foster home with fosterDogID "
                f"{update_fosterdog_id} was not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="edit-fosterdog.html",
        context={"form_data": fosterdog, "fosterdog_id": update_fosterdog_id},
    )


@router.post("/update")
def update_adoption_submit(
    request: Request,
    templates: TemplatesDep,
    update_fosterdog_id: int = Form(...),
    update_fosterdog_startDate: date = Form(...),
    update_fosterdog_endDate: date | None = Form(None),
    update_fosterdog_reasonEnded: str | None = Form(None),
):

    # Remove extra white spaces, set it to None if it ends up blank.
    cleaned_return_reason = (
        update_fosterdog_reasonEnded.strip() or None
        if update_fosterdog_reasonEnded
        else None
    )
    form_data = {
        "startDate": update_fosterdog_startDate,
        "endDate": update_fosterdog_endDate,
        "reasonEnded": cleaned_return_reason,
    }

    fosterdog = get_fosterdog(update_fosterdog_id)

    if fosterdog is None:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fosterdogs": get_fosterdogs(),
                "error": "Foster home with fosterDogID "
                f"{update_fosterdog_id} was not found.",
            },
            status_code=404,
        )

    fosterdog.update(form_data)

    if (
        form_data.get("endDate")
        and form_data["endDate"] < form_data["startDate"]
    ):

        return templates.TemplateResponse(
            request=request,
            name="edit-fosterdog.html",
            context={
                "form_data": fosterdog,
                "error": "Return date can't be before the fostering date.",
                "fosterdog_id": update_fosterdog_id,
            },
            status_code=400,
        )

    if cleaned_return_reason and form_data.get("endDate") is None:
        return templates.TemplateResponse(
            request=request,
            name="edit-fosterdog.html",
            context={
                "form_data": fosterdog,
                "error": "A return date is required to submit "
                + "a return reason.",
                "fosterdog_id": update_fosterdog_id,
            },
            status_code=400,
        )

    edited_fosterdog = update_fosterdog(update_fosterdog_id, form_data)

    if edited_fosterdog is False:
        return templates.TemplateResponse(
            request=request,
            name="dogs-in-foster.html",
            context={
                "fosterdogs": get_fosterdogs(),
                "error": "Error updating active foster home with fosterDogID "
                f"{update_fosterdog_id}.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="dogs-in-foster.html",
        context={
            "fosterdogs": get_fosterdogs(),
            "success": "Successfully modified foster home with fosterDogID "
            f"{update_fosterdog_id}.",
        },
        status_code=200,
    )
