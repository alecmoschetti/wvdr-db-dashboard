from fastapi import APIRouter, Request, Form

from app.core.helpers import get_today_date, validate_reg_date
from app.deps import TemplatesDep
from app.data.fosters import (
    get_foster,
    get_fosters,
    get_eligible_fosters,
    create_foster,
    update_foster_by_id,
    delete_foster_by_id,
)

router = APIRouter(prefix="/fosters")


@router.get("", name="fosters")
@router.get("/")
def fosters(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="fosters.html", context={"fosters": get_fosters()}
    )


@router.get("/create")
def add_foster_page(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="add-foster.html",
        context={
            "form_data": {},
            "people": get_eligible_fosters(),
            "today": get_today_date(),
        },
    )


@router.post("/create")
def add_foster(
    request: Request,
    templates: TemplatesDep,
    personID: int = Form(...),
    isActive: bool = Form(False),
    dogSizePreference: str = Form(...),
    registrationDate: str = Form(...),
):
    foster = {
        "personID": personID,
        "isActive": isActive,
        "dogSizePreference": dogSizePreference,
        "registrationDate": registrationDate,
    }
    reg_date_error = validate_reg_date(registrationDate)

    if reg_date_error:
        return templates.TemplateResponse(
            request=request,
            name="add-foster.html",
            context={
                "form_data": foster,
                "people": get_eligible_fosters(),
                "today": get_today_date(),
                "error": reg_date_error,
            },
            status_code=400,
        )

    if not create_foster(foster):
        return templates.TemplateResponse(
            request=request,
            name="add-foster.html",
            context={
                "form_data": foster,
                "people": get_eligible_fosters(),
                "today": get_today_date(),
                "error": "An error occurred when attempting to create a new foster.",
            },
            status_code=400,
        )

    return templates.TemplateResponse(
        request=request,
        name="fosters.html",
        context={
            "fosters": get_fosters(),
            "success": "Successfully created a new foster.",
        },
        status_code=200,
    )


@router.get("/update")
def update_foster_page(
    request: Request, templates: TemplatesDep, update_foster_id: int
):
    foster = get_foster(update_foster_id)

    if foster is None:
        return templates.TemplateResponse(
            request=request,
            name="fosters.html",
            context={
                "fosters": get_fosters(),
                "error": f"Foster with fosterID {update_foster_id} was not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="update-foster.html",
        context={"form_data": foster, "today": get_today_date()},
        status_code=200,
    )


@router.post("/update")
def update_dog(
    request: Request,
    templates: TemplatesDep,
    update_foster_id: int = Form(...),
    isActive: bool = Form(False),
    dogSizePreference: str = Form(...),
    registrationDate: str = Form(...),
):
    foster = {
        "fosterID": update_foster_id,
        "isActive": isActive,
        "dogSizePreference": dogSizePreference,
        "registrationDate": registrationDate,
    }
    reg_date_error = validate_reg_date(registrationDate)

    if reg_date_error:
        return templates.TemplateResponse(
            request=request,
            name="update-foster.html",
            context={
                "form_data": foster,
                "people": get_eligible_fosters(),
                "today": get_today_date(),
                "error": reg_date_error,
            },
            status_code=400,
        )

    if not update_foster_by_id(update_foster_id, foster):
        return templates.TemplateResponse(
            request=request,
            name="update-foster.html",
            context={
                "form_data": foster,
                "people": get_eligible_fosters(),
                "today": get_today_date(),
                "error": "An error occurred when attempting to update a foster.",
            },
            status_code=400,
        )

    return templates.TemplateResponse(
        request=request,
        name="fosters.html",
        context={
            "fosters": get_fosters(),
            "success": "Successfully created a new foster.",
        },
        status_code=200,
    )


@router.post("/delete")
def delete_foster(
    request: Request, templates: TemplatesDep, delete_foster_id: int = Form(...)
):
    entries_deleted = delete_foster_by_id(delete_foster_id)

    if entries_deleted:
        return templates.TemplateResponse(
            request=request,
            name="fosters.html",
            context={
                "fosters": get_fosters(),
                "success": f"Successfully deleted foster with fosterID {delete_foster_id}",
            },
            status_code=200,
        )

    return templates.TemplateResponse(
        request=request,
        name="fosters.html",
        context={
            "fosters": get_fosters(),
            "error": f"Failed to delete foster with fosterID {delete_foster_id}",
        },
        status_code=409,
    )
