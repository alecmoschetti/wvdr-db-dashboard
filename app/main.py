from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles

from app.deps import TemplatesDep
from app.web import (
    breeds,
    people,
    dogs,
    fosters,
    adopters,
    adoptions,
    fosterdogs,
)

app = FastAPI()

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(breeds.router)
app.include_router(people.router)
app.include_router(dogs.router)
app.include_router(fosters.router)
app.include_router(adopters.router)
app.include_router(adoptions.router)
app.include_router(fosterdogs.router)


@app.get("/", name="landing")
def root(request: Request, templates: TemplatesDep):
    return templates.TemplateResponse(request=request, name="landing.html")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", reload=True)
