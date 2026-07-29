from fastapi import APIRouter, Request, Form

from app.core.helpers import get_today_date, validate_reg_date
from app.deps import TemplatesDep
from app.data.adopters import (
    get_adopter,
    get_adopters,
    get_eligible_adopters,
    create_adopter,
    update_adopter_by_id,
    delete_adopter_by_id,
)

router = APIRouter(prefix="/adopters")


@router.get("", name="adopters")
@router.get("/")
def adopters(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="adopters.html", context={"adopters": get_adopters()}
    )


@router.get("/create")
def add_adopter_page(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="add-adopter.html",
        context={
            "form_data": {},
            "people": get_eligible_adopters(),
            "today": get_today_date(),
        },
    )


@router.post("/create")
def add_adopter(
    request: Request,
    templates: TemplatesDep,
    personID: int = Form(...),
    isActive: bool = Form(False),
    dogSizePreference: str = Form(...),
    registrationDate: str = Form(...),
):
    adopter = {
        "personID": personID,
        "isActive": isActive,
        "dogSizePreference": dogSizePreference,
        "registrationDate": registrationDate,
    }
    reg_date_error = validate_reg_date(registrationDate)

    if reg_date_error:
        return templates.TemplateResponse(
            request=request,
            name="add-adopter.html",
            context={
                "form_data": adopter,
                "people": get_eligible_adopters(),
                "today": get_today_date(),
                "error": reg_date_error,
            },
            status_code=400,
        )

    if not create_adopter(adopter):
        return templates.TemplateResponse(
            request=request,
            name="add-adopter.html",
            context={
                "form_data": adopter,
                "people": get_eligible_adopters(),
                "today": get_today_date(),
                "error": "An error occurred when attempting to create a new adopter.",
            },
            status_code=400,
        )

    return templates.TemplateResponse(
        request=request,
        name="adopters.html",
        context={
            "adopters": get_adopters(),
            "success": "Successfully created a new adopter.",
        },
        status_code=200,
    )


@router.get("/update")
def update_adopter_page(
    request: Request, templates: TemplatesDep, update_adopter_id: int
):
    adopter = get_adopter(update_adopter_id)

    if adopter is None:
        return templates.TemplateResponse(
            request=request,
            name="adopters.html",
            context={
                "adopters": get_adopters(),
                "error": f"adopter with adopterID {update_adopter_id} was not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="update-adopter.html",
        context={"form_data": adopter, "today": get_today_date()},
        status_code=200,
    )


@router.post("/update")
def update_dog(
    request: Request,
    templates: TemplatesDep,
    update_adopter_id: int = Form(...),
    isActive: bool = Form(False),
    dogSizePreference: str = Form(...),
    registrationDate: str = Form(...),
):
    adopter = {
        "adopterID": update_adopter_id,
        "isActive": isActive,
        "dogSizePreference": dogSizePreference,
        "registrationDate": registrationDate,
    }
    reg_date_error = validate_reg_date(registrationDate)

    if reg_date_error:
        return templates.TemplateResponse(
            request=request,
            name="update-adopter.html",
            context={
                "form_data": adopter,
                "people": get_eligible_adopters(),
                "today": get_today_date(),
                "error": reg_date_error,
            },
            status_code=400,
        )

    if not update_adopter_by_id(update_adopter_id, adopter):
        return templates.TemplateResponse(
            request=request,
            name="update-adopter.html",
            context={
                "form_data": adopter,
                "people": get_eligible_adopters(),
                "today": get_today_date(),
                "error": "An error occurred when attempting to update a adopter.",
            },
            status_code=400,
        )

    return templates.TemplateResponse(
        request=request,
        name="adopters.html",
        context={
            "adopters": get_adopters(),
            "success": "Successfully created a new adopter.",
        },
        status_code=200,
    )


@router.post("/delete")
def delete_adopter(
    request: Request, templates: TemplatesDep, delete_adopter_id: int = Form(...)
):
    entries_deleted = delete_adopter_by_id(delete_adopter_id)

    if entries_deleted:
        return templates.TemplateResponse(
            request=request,
            name="adopters.html",
            context={
                "adopters": get_adopters(),
                "success": f"Successfully deleted adopter with adopterID {delete_adopter_id}",
            },
            status_code=200,
        )

    return templates.TemplateResponse(
        request=request,
        name="adopters.html",
        context={
            "adopters": get_adopters(),
            "error": f"Failed to delete adopter with adopterID {delete_adopter_id}",
        },
        status_code=409,
    )
