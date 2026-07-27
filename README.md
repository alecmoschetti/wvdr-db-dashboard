# Willamette Valley Dog Rescue DB Admin

Authors: Alec Moschetti & Richard Larson

## Running the Application (For Development)

In the repo root, (after setting up the virtual environment and installing dependencies)
run the command: `python3 -m app.main`
OR you can use the server command itself via: `uvicorn app.main:app --reload`

## Tools

This 3-tier web application uses `FastAPI` as the application framework to serve `Jinja2` templates
to allow an admin to send and retrieve queries between the WVDR MySQL database.

We are linting and formatting using `ruff`
and using the `uv` package and virtual environment manager.
Simply install `uv` and run `uv sync` after cloning the repository to 
create a Python virtual environment with all the needed project dependencies.

### Formatting

For formatting Jinja2 templates, use the `djlint` tool,
a development dependency.

```bash
djlint app/templates/ --reformat --profile jinja
```

## `.env`

Create a `.env` file at the root of the repository and put the corresponding
secrets in there necessary for the MySQL db connection.
I.e.,

* MYSQL_HOST
* MYSQL_USER
* MYSQL_PASSWORD
* MYSQL_DB

## Sources

* [FastAPI documentation](https://fastapi.tiangolo.com/tutorial)
    * [FastAPI Bigger Applications - Multiple Files](https://fastapi.tiangolo.com/tutorial/bigger-applications/) 
* [Jinja2 documentation](https://jinja.palletsprojects.com/en/stable)
* [MySQL Python Connector documentation](https://dev.mysql.com/doc/connector-python/en/connector-python-introduction.html)
* [Python package & project manager - uv](https://docs.astral.sh/uv/)
* [djLint docs for Jinja HTML formatting](https://djlint.com/)
* [Black Formatter docs](https://black.readthedocs.io/en/stable/usage_and_configuration/the_basics.html)
* [FastAPI & MySQL blog post](https://tecadmin.net/working-with-python-fastapi-and-mysql/)
