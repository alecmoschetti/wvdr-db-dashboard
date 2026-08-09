from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse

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
        request=request,
        name="adopters.html",
        context={
            "adopters": get_adopters(),
        },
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
    dogSizePreference: str = Form(...),
    registrationDate: str = Form(...),
):
    adopter = {
        "personID": personID,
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
                "error": "An error occurred when creating a new Adopter.",
            },
            status_code=400,
        )

    return RedirectResponse(
        url="/adopters",
        status_code=303,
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
                "error": f"Adopter with adopterID {update_adopter_id} was "
                + "not found.",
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
def update_adopter(
    request: Request,
    templates: TemplatesDep,
    update_adopter_id: int = Form(...),
    dogSizePreference: str = Form(...),
    registrationDate: str = Form(...),
):
    adopter = get_adopter(update_adopter_id)

    if adopter is None:
        return templates.TemplateResponse(
            request=request,
            name="adopters.html",
            context={
                "adopters": get_adopters(),
                "error": f"Adopter with adopterID {update_adopter_id} was "
                + "not found.",
            },
            status_code=404,
        )

    adopter["dogSizePreference"] = dogSizePreference
    adopter["registrationDate"] = registrationDate

    reg_date_error = validate_reg_date(registrationDate)

    if reg_date_error:
        return templates.TemplateResponse(
            request=request,
            name="update-adopter.html",
            context={
                "form_data": adopter,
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
                "today": get_today_date(),
                "error": "An error occurred when attempting to update an "
                + "adopter.",
            },
            status_code=400,
        )

    return RedirectResponse(
        url="/adopters",
        status_code=303,
    )


@router.post("/delete")
def delete_adopter(
    request: Request,
    templates: TemplatesDep,
    delete_adopter_id: int = Form(...),
):
    entries_deleted = delete_adopter_by_id(delete_adopter_id)

    if entries_deleted:
        return RedirectResponse(
            url="/adopters",
            status_code=303,
        )

    return templates.TemplateResponse(
        request=request,
        name="adopters.html",
        context={
            "adopters": get_adopters(),
            "error": "Failed to delete adopter with adopterID "
            + f"{delete_adopter_id}",
        },
        status_code=409,
    )
