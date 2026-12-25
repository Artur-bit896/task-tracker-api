from enum import Enum

from pydantic import BaseModel, Field, field_validator


class TaskStatus(str, Enum):
    todo = "todo"
    in_progress = "in_progress"
    done = "done"


def validating_title(value):
    if value is None:
        raise ValueError("это поле не может быть значением Null")

    if not isinstance(value, str):
        return value

    cln_title = value.strip()

    if cln_title == "":
        raise ValueError(
            "Это название не может быть использовано так как состоит только из пробелов"
        )

    return cln_title


class TaskCreate(BaseModel):
    title: str = Field(..., max_length=200)
    description: str | None = None
    status: TaskStatus = TaskStatus.todo

    @field_validator("title", mode="before")
    @classmethod
    def clean_title_validating(cls, value):
        return validating_title(value)


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=200)
    description: str | None = None
    status: TaskStatus | None = None

    @field_validator("title", mode="before")
    @classmethod
    def clean_title_validating(cls, value):
        return validating_title(value)

    @field_validator("status", mode="before")
    @classmethod
    def null_is_not_valid(cls, value):
        if value is None:
            raise ValueError("это поле не может быть значением Null")
        return value
