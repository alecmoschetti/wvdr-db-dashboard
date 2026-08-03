from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles

from app.deps import TemplatesDep
from app.data.reset import reset_db
from app.web import (
    breeds,
    people,
    dogs,
    fosters,
    adopters,
    adoptions,
    fostered,
)

app = FastAPI()

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(breeds.router)
app.include_router(people.router)
app.include_router(dogs.router)
app.include_router(fosters.router)
app.include_router(adopters.router)
app.include_router(adoptions.router)
app.include_router(fostered.router)


@app.get("/", name="landing")
def root(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(request=request, name="landing.html")


@app.post("/reset", name="reset")
def reset(request: Request, templates: TemplatesDep):
    did_reset = reset_db()

    if not did_reset:
        return templates.TemplateResponse(
            request=request,
            name="landing.html",
            context={"error": "Database reset failed!"},
        )

    return templates.TemplateResponse(
        request=request,
        name="landing.html",
        context={"success": "Entire database was successfully reset."},
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", reload=True)
