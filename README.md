# hello-pydantic-polymorphism

This is a simple example demonstrating polymorphism using Pydantic models in Python.

```bash
curl -i \ 
    -X POST http://localhost:8000/animals \
    --header "Content-Type: application/json" \
    --data '{"type": "dog", "name": "Nero", "weight": 3.0, "owner": "Stig"}'
``` 

```bash
curl -i \ 
    -X POST http://localhost:8000/animals \
    --header "Content-Type: application/json" \
    --data '{"type": "cat", "name": "Whiskers", "color": "black"}'
```

```bash
curl -i \ 
    -X GET http://localhost:8000/animals
```

```bash
curl -i \ 
    -X GET http://localhost:8000/animals/Whiskers
```

## Run the application

```bash
uv run fastapi dev
```
