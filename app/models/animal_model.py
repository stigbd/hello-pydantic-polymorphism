from abc import ABC
from typing import Annotated, Literal, Union
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Animal(BaseModel, ABC):
    id: UUID = Field(default_factory=uuid4)
    type: str
    name: str
    weight: Annotated[float, Field(gt=0)]
    age: Annotated[int, Field(ge=0)]


class Cat(Animal):
    type: Literal["cat"]
    owns: str


class Dog(Animal):
    type: Literal["dog"]
    owner: str


AnimalUnion = Annotated[Union[Cat, Dog], Field(discriminator="type")]
