"""FastAPI example for a small in-memory items microservice."""

from threading import Lock

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)


class Item(BaseModel):
    id: int
    name: str


app = FastAPI(title="Items Microservice", version="1.0.0")
items: dict[int, Item] = {}
next_id = 1
items_lock = Lock()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/items", response_model=list[Item])
def list_items() -> list[Item]:
    with items_lock:
        return list(items.values())


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate) -> Item:
    global next_id

    name = payload.name.strip()
    if not name:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Name must contain a non-whitespace character",
        )

    with items_lock:
        item = Item(id=next_id, name=name)
        items[next_id] = item
        next_id += 1
    return item


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    with items_lock:
        item = items.get(item_id)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@app.delete("/items/{item_id}")
def delete_item(item_id: int) -> dict[str, int]:
    with items_lock:
        item = items.pop(item_id, None)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return {"deleted": item.id}
