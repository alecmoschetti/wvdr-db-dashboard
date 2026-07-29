from fastapi import APIRouter, Request, Form

from app.core.helpers import get_today_date
from app.deps import TemplatesDep
from app.data.people import (
    get_people,
    delete_person,
    create_person,
    get_person,
    update_person,
)

router = APIRouter(prefix="/people")

STATES = [
    ("AL", "Alabama"),
    ("AK", "Alaska"),
    ("AZ", "Arizona"),
    ("AR", "Arkansas"),
    ("CA", "California"),
    ("CO", "Colorado"),
    ("CT", "Connecticut"),
    ("DE", "Delaware"),
    ("FL", "Florida"),
    ("GA", "Georgia"),
    ("HI", "Hawaii"),
    ("ID", "Idaho"),
    ("IL", "Illinois"),
    ("IN", "Indiana"),
    ("IA", "Iowa"),
    ("KS", "Kansas"),
    ("KY", "Kentucky"),
    ("LA", "Louisiana"),
    ("ME", "Maine"),
    ("MD", "Maryland"),
    ("MA", "Massachusetts"),
    ("MI", "Michigan"),
    ("MN", "Minnesota"),
    ("MS", "Mississippi"),
    ("MO", "Missouri"),
    ("MT", "Montana"),
    ("NE", "Nebraska"),
    ("NV", "Nevada"),
    ("NH", "New Hampshire"),
    ("NJ", "New Jersey"),
    ("NM", "New Mexico"),
    ("NY", "New York"),
    ("NC", "North Carolina"),
    ("ND", "North Dakota"),
    ("OH", "Ohio"),
    ("OK", "Oklahoma"),
    ("OR", "Oregon"),
    ("PA", "Pennsylvania"),
    ("RI", "Rhode Island"),
    ("SC", "South Carolina"),
    ("SD", "South Dakota"),
    ("TN", "Tennessee"),
    ("TX", "Texas"),
    ("UT", "Utah"),
    ("VT", "Vermont"),
    ("VA", "Virginia"),
    ("WA", "Washington"),
    ("WV", "West Virginia"),
    ("WI", "Wisconsin"),
    ("WY", "Wyoming"),
]


def clean_person_form(form_data: dict) -> dict:
    return {
        key: value.strip() or None if value is not None else None
        for key, value in form_data.items()
    }


def validate_person_data(form_data: dict) -> str | None:
    required_fields = [
        "firstName",
        "lastName",
        "address",
        "city",
        "stateChars",
        "zip",
    ]

    missing_fields = [field for field in required_fields if not form_data.get(field)]

    if missing_fields:
        return "All required fields must be filled out."

    if form_data["phone"] is None and form_data["email"] is None:
        return "A phone number or email address is required."

    return None


@router.get("", name="people")
@router.get("/")
def people(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request, name="people.html", context={"people": get_people()}
    )


@router.get("/create")
def add_person_page(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(
        request=request,
        name="add-person.html",
        context={"states": STATES, "form_data": {}},
    )


@router.post("/create")
def add_person_submit(
    request: Request,
    templates: TemplatesDep,
    create_person_fname: str = Form(...),
    create_person_lname: str = Form(...),
    create_person_phone: str | None = Form(None),
    create_person_email: str | None = Form(None),
    create_person_address: str = Form(...),
    create_person_city: str = Form(...),
    create_person_state: str = Form(...),
    create_person_zip: str = Form(...),
    create_person_notes: str | None = Form(None),
):

    form_data = clean_person_form(
        {
            "firstName": create_person_fname,
            "lastName": create_person_lname,
            "phone": create_person_phone,
            "email": create_person_email,
            "address": create_person_address,
            "city": create_person_city,
            "stateChars": create_person_state,
            "zip": create_person_zip,
            "notes": create_person_notes,
        }
    )

    error = validate_person_data(form_data)

    if error:
        return templates.TemplateResponse(
            request=request,
            name="add-person.html",
            context={
                "states": STATES,
                "error": error,
                "form_data": form_data,
            },
            status_code=400,
        )

    form_data["dateCreated"] = get_today_date()
    create_person_id = create_person(form_data)

    if create_person_id is not None:
        return templates.TemplateResponse(
            request=request,
            name="people.html",
            context={
                "people": get_people(),
                "success": "Successfully added new person "
                f'"{form_data["firstName"]} {form_data["lastName"]}"',
            },
            status_code=200,
        )

    return templates.TemplateResponse(
        request=request,
        name="add-person.html",
        context={
            "states": STATES,
            "error": "An error occured when attempting to create " + "a new person.",
            "form_data": form_data,
        },
        status_code=400,
    )


@router.get("/update")
def get_person_by_id(
    request: Request,
    templates: TemplatesDep,
    update_person_id: int,
):
    person = get_person(update_person_id)

    if person is None:
        return templates.TemplateResponse(
            request=request,
            name="people.html",
            context={
                "people": get_people(),
                "error": "Person with personID " f"{update_person_id} was not found.",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request=request,
        name="edit-person.html",
        context={
            "form_data": person,
            "person_id": update_person_id,
            "states": STATES,
        },
    )


@router.post("/update")
def update_person_submit(
    request: Request,
    templates: TemplatesDep,
    update_person_id: int = Form(...),
    update_person_fname: str = Form(...),
    update_person_lname: str = Form(...),
    update_person_phone: str | None = Form(None),
    update_person_email: str | None = Form(None),
    update_person_address: str = Form(...),
    update_person_city: str = Form(...),
    update_person_state: str = Form(...),
    update_person_zip: str = Form(...),
    update_person_notes: str | None = Form(None),
):

    form_data = clean_person_form(
        {
            "firstName": update_person_fname,
            "lastName": update_person_lname,
            "phone": update_person_phone,
            "email": update_person_email,
            "address": update_person_address,
            "city": update_person_city,
            "stateChars": update_person_state,
            "zip": update_person_zip,
            "notes": update_person_notes,
        }
    )

    error = validate_person_data(form_data)

    if error:
        return templates.TemplateResponse(
            request=request,
            name="edit-person.html",
            context={
                "states": STATES,
                "error": error,
                "form_data": form_data,
                "person_id": update_person_id,
            },
            status_code=400,
        )

    if not update_person(update_person_id, form_data):
        return templates.TemplateResponse(
            request=request,
            name="people.html",
            context={
                "people": get_people(),
                "error": "Could not update person with personID "
                f"{update_person_id}.",
            },
            status_code=409,
        )

    return templates.TemplateResponse(
        request=request,
        name="people.html",
        context={
            "people": get_people(),
            "success": "Successfully updated person with personID "
            f"{update_person_id}.",
        },
        status_code=200,
    )


@router.post("/delete")
def delete_person_by_id(
    request: Request,
    templates: TemplatesDep,
    delete_person_id: int = Form(...),
):
    entries_deleted = delete_person(delete_person_id)

    if entries_deleted == 0:
        return templates.TemplateResponse(
            request=request,
            name="people.html",
            context={
                "people": get_people(),
                "error": "Could not delete person with personID "
                f"{delete_person_id}.",
            },
            status_code=409,
        )

    return templates.TemplateResponse(
        request=request,
        name="people.html",
        context={
            "people": get_people(),
            "success": "Successfully deleted person with personID "
            f"{delete_person_id}.",
        },
        status_code=200,
    )
