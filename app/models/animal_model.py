from abc import ABC
from typing import Annotated, Literal, Union

from pydantic import BaseModel, Field


class Animal(BaseModel, ABC):
    name: str
    weight: float
    type: str


class Cat(Animal):
    type: Literal["cat"]
    owns: str


class Dog(Animal):
    type: Literal["dog"]
    owner: str


AnimalUnion = Annotated[Union[Cat, Dog], Field(discriminator="type")]
