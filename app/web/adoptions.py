from fastapi import APIRouter, Request, Form
from datetime import date

from app.deps import TemplatesDep
from app.data.adoptions import (
    get_adoptions,
    get_adoption,
    update_adoption,
    get_adoptable_dogs,
    create_adoption,
    return_dog,
)
from app.data.adopters import get_adopters

router = APIRouter(prefix="/adoptions")


@router.get("", name="adoptions")
@router.get("/")
def adoptions(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="adoptions.html",
        context={"adoptions": get_adoptions()},
    )


@router.get("/create")
def add_adoption_page(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="add-adoption.html",
        context={
            "adoptable_dogs": get_adoptable_dogs(),
            "adopters": get_adopters(),
            "today": date.today(),
        },
    )


@router.post("/create")
def add_adoption_submit(
    request: Request,
    templates: TemplatesDep,
    create_adoption_dog_id: int = Form(...),
    create_adoption_adopter_id: int = Form(...),
    create_adoption_adoptionDate: date = Form(...),
):
    form_data = {
        "dogID": create_adoption_dog_id,
        "adopterID": create_adoption_adopter_id,
        "adoptionDate": create_adoption_adoptionDate,
    }

    new_adoption_id = create_adoption(form_data)

    if new_adoption_id is not None:
        return templates.TemplateResponse(
            request=request,
            name="adoptions.html",
            context={
                "adoptions": get_adoptions(),
                "success": "Successfully assigned dog with dogID "
                + f"{create_adoption_dog_id} to adopter with adopterID "
                + f"{create_adoption_adopter_id}",
            },
            status_code=200,
        )

    return templates.TemplateResponse(
        request=request,
        name="add-adoption.html",
        context={
            "adoptable_dogs": get_adoptable_dogs(),
            "adopters": get_adopters(),
            "today": date.today(),
            "error": "An error occured when attempting to execute "
            + "the adoption.",
        },
        status_code=400,
    )


@router.get("/return")
def navigate_return_page(
    request: Request, templates: TemplatesDep, return_adoption_id: int
):

    adoption = get_adoption(return_adoption_id)

    if adoption is None:
        return templates.TemplateResponse(
            request=request,
            name="adoptions.html",
            context={
                "adoptions": get_adoptions(),
                "error": "Adoption with adoptionID "
                f"{return_adoption_id} was not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="return-adopted-dog.html",
        context={"form_data": adoption, "adoption_id": return_adoption_id},
        status_code=200,
    )


@router.post("/return")
def return_adoption_submit(
    request: Request,
    templates: TemplatesDep,
    return_adoption_id: int = Form(...),
    return_adoption_adoptionDate: date = Form(...),
    return_adoption_returnDate: date = Form(...),
    return_adoption_returnReason: str | None = Form(None),
):

    # Remove extra white spaces, set it to None if it ends up blank.
    cleaned_return_reason = (
        return_adoption_returnReason.strip() or None
        if return_adoption_returnReason
        else None
    )
    form_data = {
        "adoptionDate": return_adoption_adoptionDate,
        "returnDate": return_adoption_returnDate,
        "returnReason": cleaned_return_reason,
    }

    adoption = get_adoption(return_adoption_id)

    if adoption is None:
        return templates.TemplateResponse(
            request=request,
            name="adoptions.html",
            context={
                "adoptions": get_adoptions(),
                "error": "Adoption with adoptionID "
                f"{return_adoption_id} was not found.",
            },
            status_code=404,
        )

    adoption.update(form_data)

    if (
        form_data.get("returnDate")
        and form_data["returnDate"] < form_data["adoptionDate"]
    ):

        return templates.TemplateResponse(
            request=request,
            name="return-adopted-dog.html",
            context={
                "form_data": adoption,
                "error": "Return date can't be before the adoption date.",
                "adoption_id": return_adoption_id,
            },
            status_code=400,
        )

    if cleaned_return_reason and form_data.get("returnDate") is None:
        return templates.TemplateResponse(
            request=request,
            name="return-adopted-dog.html",
            context={
                "form_data": adoption,
                "error": "A return date is required to submit "
                + "a return reason.",
                "adoption_id": return_adoption_id,
            },
            status_code=400,
        )

    returned_adoption = return_dog(return_adoption_id, form_data)

    if returned_adoption is False:
        return templates.TemplateResponse(
            request=request,
            name="adoptions.html",
            context={
                "adoptions": get_adoptions(),
                "error": "Error returning adoption with adoptionID "
                f"{return_adoption_id}.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="adoptions.html",
        context={
            "adoptions": get_adoptions(),
            "success": "Adoption with adoption ID "
            + f"{return_adoption_id} successfully returned.",
        },
        status_code=200,
    )


@router.get("/update")
def get_adoption_by_id(
    request: Request,
    templates: TemplatesDep,
    update_adoption_id: int,
):
    adoption = get_adoption(update_adoption_id)

    if adoption is None:
        return templates.TemplateResponse(
            request=request,
            name="adoptions.html",
            context={
                "adoptions": get_adoptions(),
                "error": "Adoption with adoptionID "
                f"{update_adoption_id} was not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="edit-adoption.html",
        context={"form_data": adoption, "adoption_id": update_adoption_id},
    )


@router.post("/update")
def update_adoption_submit(
    request: Request,
    templates: TemplatesDep,
    update_adoption_id: int = Form(...),
    update_adoption_adoptionDate: date = Form(...),
    update_adoption_returnDate: date | None = Form(None),
    update_adoption_returnReason: str | None = Form(None),
):

    # Remove extra white spaces, set it to None if it ends up blank.
    cleaned_return_reason = (
        update_adoption_returnReason.strip() or None
        if update_adoption_returnReason
        else None
    )
    form_data = {
        "adoptionDate": update_adoption_adoptionDate,
        "returnDate": update_adoption_returnDate,
        "returnReason": cleaned_return_reason,
    }

    adoption = get_adoption(update_adoption_id)

    if adoption is None:
        return templates.TemplateResponse(
            request=request,
            name="adoptions.html",
            context={
                "adoptions": get_adoptions(),
                "error": "Adoption with adoptionID "
                f"{update_adoption_id} was not found.",
            },
            status_code=404,
        )

    adoption.update(form_data)

    if (
        form_data.get("returnDate")
        and form_data["returnDate"] < form_data["adoptionDate"]
    ):

        return templates.TemplateResponse(
            request=request,
            name="edit-adoption.html",
            context={
                "form_data": adoption,
                "error": "Return date can't be before the adoption date.",
                "adoption_id": update_adoption_id,
            },
            status_code=400,
        )

    if cleaned_return_reason and form_data.get("returnDate") is None:
        return templates.TemplateResponse(
            request=request,
            name="edit-adoption.html",
            context={
                "form_data": adoption,
                "error": "A return date is required to submit "
                + "a return reason.",
                "adoption_id": update_adoption_id,
            },
            status_code=400,
        )

    edited_adoption = update_adoption(update_adoption_id, form_data)

    if edited_adoption is False:
        return templates.TemplateResponse(
            request=request,
            name="adoptions.html",
            context={
                "adoptions": get_adoptions(),
                "error": "Error updating adoption with adoptionID "
                f"{update_adoption_id}.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="adoptions.html",
        context={
            "adoptions": get_adoptions(),
            "success": "Successfully modified adoption with adoptionID "
            f"{update_adoption_id}.",
        },
        status_code=200,
    )
