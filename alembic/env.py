from logging.config import fileConfig

from sqlalchemy import text

from alembic import context
from app import models  # noqa: F401  # registers the tables in Base.metadata
from app.config.db import engine
from app.models.base import SCHEMA, Base

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


def include_object(obj, name, type_, reflected, compare_to):
    if type_ == "table":
        return obj.schema == SCHEMA
    return True


OPTIONS = {
    "target_metadata": Base.metadata,
    "include_schemas": True,
    "include_object": include_object,
    "version_table_schema": SCHEMA,
}


def run_migrations_offline() -> None:
    context.configure(url=engine.url, literal_binds=True, dialect_opts={"paramstyle": "named"}, **OPTIONS)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    with engine.connect() as connection:
        context.configure(connection=connection, compare_type=True, **OPTIONS)
        with context.begin_transaction():
            connection.execute(text(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA}"))
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
