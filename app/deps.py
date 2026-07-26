"""A module for all needed route dependencies"""
from typing import Annotated

from fastapi import Depends
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="app/templates")

async def get_templates():
    """A simple dependency to inject templating to all routes"""
    return templates

TemplatesDep = Annotated[Jinja2Templates, Depends(get_templates)]
