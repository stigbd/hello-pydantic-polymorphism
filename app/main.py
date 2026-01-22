from fastapi import FastAPI, HTTPException

from app.adapters.animal_adapter import AnimalDBAdapter
from app.models.animal_model import AnimalUnion

app = FastAPI()

animal_db_adapter = AnimalDBAdapter()


@app.post("/animals")
async def create_animal(animal: AnimalUnion) -> AnimalUnion:
    animal_db_adapter.add_animal(animal)
    return animal


@app.get("/animals")
async def get_animal() -> list[AnimalUnion]:
    return animal_db_adapter.get_animals()


@app.get("/animals/{name}")
async def get_animal_by_name(name: str) -> AnimalUnion:
    animal = animal_db_adapter.get_animal_by_name(name)
    if animal:
        return animal
    raise HTTPException(status_code=404, detail="Animal not found")
