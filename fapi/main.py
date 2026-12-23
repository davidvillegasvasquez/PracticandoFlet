#Correr el servidor: uv run fastapi dev
#Ver la documentación automática e interactiva de tu api: http://127.0.0.1:8000/docs y la documentación alternativa: http://127.0.0.1:8000/redoc

from fastapi import FastAPI

#Aquí la variable app será una "instancia" de la clase FastAPI. Este será el punto principal de interacción para crear toda su API.
app = FastAPI()

"""
@app.get("/")
async def root():
    return {"mensaje": "Hola mundo !!!"}

#Usando urls tipo parámetros de ruta:
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id+3}

from enum import Enum
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"

@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}

    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}

    return {"model_name": model_name, "message": "Have some residuals"}



#Usando urls tipo parámetros de consulata:
#Cuando se declaran otros parámetros de función que no forman parte de los parámetros de ruta, se interpretan automáticamente como parámetros de "consulta".
#Url con parámetros de consulta Ej:
#http://127.0.0.1:8000/items/?skip=0&limit=10. La consulta es el conjunto de pares clave-valor que aparecen después de la ?URL, separados por &caracteres. Como forman parte de la URL, son cadenas de caracteres "naturalmente".
#Pero cuando los declaras con tipos de Python (en el ejemplo anterior, como int), se convierten a ese tipo y se validan contra él. Todos los procesos que se aplican a los parámetros de ruta también se aplican a los parámetros de consulta.

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

@app.get("/items/")
async def read_item(skip: str = 0, limit: str = 10):
    return {"skip": skip, "limit": limit}#fake_items_db[skip : skip + limit]


#Parametros opcionales:
@app.get("/items/{item_id}")
async def read_item(item_id: str, q: str | None = None):
    if q:
        return {"item_id": item_id, "q": q}
    return {"item_id": item_id}

"""
#Múltiples parámetros de ruta y de consulta:
@app.get("/users/{user_id}/items/{item_id}")
async def read_user_item(
    user_id: int, item_id: str, q: str | None = None, short: bool = False
):
    item = {"item_id": item_id, "owner_id": user_id}
    if q:
        item.update({"q": q})
    if not short:
        item.update(
            {"descripción": "short es F/false o no tiene el param de consuta short."}
        )
    return item
