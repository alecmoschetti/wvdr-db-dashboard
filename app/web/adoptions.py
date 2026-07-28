from fastapi import APIRouter, Request, Form
from datetime import date

from app.deps import TemplatesDep
from app.data.adoptions import get_adoptions, get_adoption, update_adoption

router = APIRouter(prefix="/adoptions")


@router.get("", name="adoptions")
@router.get("/")
def fosters(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="adoptions.html",
        context={"adoptions": get_adoptions()},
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
