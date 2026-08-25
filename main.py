from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from endpoints.item import router as item_router
from repositories.json_file import JsonItemRepository

# from repositories.sqlite import SqliteItemRepository


@asynccontextmanager
async def lifespan(app: FastAPI):
    # This is the one line that changes to swap storage backends
    # (e.g. PostgresItemRepository(dsn) or DynamoItemRepository(table)).
    # Nothing in services or endpoints needs to change.
    repository = JsonItemRepository("data.json")
    await repository.init()
    app.state.item_repository = repository
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(item_router)


@app.get("/")
def root():
    return {"status": 200}


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
