"""
Docstring for schemas.auth
"""

from typing import Annotated

from fastapi.security import OAuth2PasswordBearer
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import status
from fastapi import Depends
from fastapi.exceptions import HTTPException

from pydantic import TypeAdapter
from pydantic import EmailStr
from pydantic import ValidationError


__all__ = (
    "OAuth2CustomPasswordBearer",
    "OAuth2PasswordRequestForm",
    "OAuth2CustomPasswordRequestForm",
)


TA = TypeAdapter(EmailStr)
OAuth2CustomPasswordBearer = OAuth2PasswordBearer(tokenUrl="token")


def OAuth2CustomPasswordRequestForm(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
):
    """
    Added custom validators

    :param form_data: OAuth2PasswordRequestForm data
    :type form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
    """
    try:
        TA.validate_python(form_data.username)
    except ValidationError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error.errors(),
        )

    return form_data
