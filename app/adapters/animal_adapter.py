from pydantic import TypeAdapter

from app.models.animal_model import AnimalUnion


class AnimalDBAdapter:
    animals_db = [
        {"type": "cat", "age": 3, "name": "Whiskers", "weight": 4.5, "owns": "Alice"},
        {"type": "dog", "age": 5, "name": "Buddy", "weight": 20.0, "owner": "Bob"},
    ]

    @classmethod
    def get_animals(cls) -> list[AnimalUnion]:
        result = []
        for i, animal in enumerate(cls.animals_db):
            result.append(TypeAdapter(AnimalUnion).validate_python(animal))
        return result

    @classmethod
    def get_animal_by_name(cls, name: str) -> AnimalUnion | None:
        for animal in cls.animals_db:
            if animal["name"] == name:
                return TypeAdapter(AnimalUnion).validate_python(animal)
        return None

    @classmethod
    def add_animal(cls, animal: AnimalUnion) -> None:
        cls.animals_db.append(animal.model_dump())
