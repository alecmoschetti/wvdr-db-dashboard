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

## Deploying on the School Server

### `.env`

Create a `.env` file at the root of the repository and put the corresponding
secrets in there necessary for the MySQL db connection.
I.e.,

* MYSQL_HOST
* MYSQL_USER
* MYSQL_PASSWORD
* MYSQL_DB

### `gunicorn` & `uvicorn`

FastAPI applications are meant to be served via an ASGI server 
which is a different model (it's asynchronous) than the WSGI server (synchronous).

So to deploy it on the school's servers using `gunicorn`,
we had to look up and find a way to get it to work.

A blog post on oneuptime.com (linked below in the sources),
gave a solution that we adapted from.

After the latest changes are pulled from Git,
and the newest sql stored procedures are sourced in the school DB,
and the `uv` python tool is downloaded and in your PATH,
then run the following command to serve the application.

```bash
uv run gunicorn app.main:app -k uvicorn.workers.UvicornWorker -b 0.0.0.0:<PORT_NUM> -D
```

Could be an interesting upgrade to put the `gunicorn` specifications 
in a config file for less typing.

## Sources

* [FastAPI documentation](https://fastapi.tiangolo.com/tutorial)
    * [FastAPI Bigger Applications - Multiple Files](https://fastapi.tiangolo.com/tutorial/bigger-applications/) 
* [Jinja2 documentation](https://jinja.palletsprojects.com/en/stable)
* [MySQL Python Connector documentation](https://dev.mysql.com/doc/connector-python/en/connector-python-introduction.html)
* [Python package & project manager - uv](https://docs.astral.sh/uv/)
* [djLint docs for Jinja HTML formatting](https://djlint.com/)
* [Black Formatter docs](https://black.readthedocs.io/en/stable/usage_and_configuration/the_basics.html)
* [FastAPI & MySQL blog post](https://tecadmin.net/working-with-python-fastapi-and-mysql/)
* [oneuptime uvicorn gunicorn blog post](https://oneuptime.com/blog/post/2026-02-03-python-uvicorn-production/view)
