from typing import Annotated
from fastapi import FastAPI, Depends, Request
from fastapi.responses import JSONResponse
from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

import uvicorn
import httpx


app = FastAPI()
HTTPXClientInstrumentor().instrument()
FastAPIInstrumentor().instrument_app(app)


@app.middleware("http")
async def log_headers_middleware(request: Request, call_next):
    for name, value in request.headers.items():
        print(f"Header: {name}={value}")
    response = await call_next(request)
    return response


async def get_async_client():
    async with httpx.AsyncClient(
        base_url="https://www.anapioficeandfire.com/api"
    ) as client:
        yield client


@app.get("/books")
async def read_books(client: Annotated[httpx.AsyncClient, Depends(get_async_client)]):
    """
    Returns a list of Ice and Fire books.
    """
    response = await client.get("/books")
    return JSONResponse(content=response.json(), status_code=response.status_code)


@app.get("/books/{book_id}")
async def read_book(book_id: int, client: Annotated[httpx.AsyncClient, Depends(get_async_client)]):
    """
    Returns a specific Ice and Fire book by ID.
    """
    response = await client.get(f"/books/{book_id}")
    return JSONResponse(content=response.json(), status_code=response.status_code)


@app.get("/houses")
async def read_houses(client: Annotated[httpx.AsyncClient, Depends(get_async_client)]):
    """
    Returns a list of Ice and Fire houses.
    """
    response = await client.get("/houses")
    return JSONResponse(content=response.json(), status_code=response.status_code)


@app.get("/houses/{house_id}")
async def read_house(house_id: int, client: Annotated[httpx.AsyncClient, Depends(get_async_client)]):
    """
    Returns a specific Ice and Fire house by ID.
    """
    response = await client.get(f"/houses/{house_id}")
    return JSONResponse(content=response.json(), status_code=response.status_code)


@app.get("/characters")
async def read_characters(client: Annotated[httpx.AsyncClient, Depends(get_async_client)]):
    """
    Returns a list of Ice and Fire characters.
    """
    response = await client.get("/characters")
    return JSONResponse(content=response.json(), status_code=response.status_code)


@app.get("/characters/{character_id}")
async def read_character(character_id: int, client: Annotated[httpx.AsyncClient, Depends(get_async_client)]):
    """
    Returns a specific Ice and Fire character by ID.
    """
    response = await client.get(f"/characters/{character_id}")
    return JSONResponse(content=response.json(), status_code=response.status_code)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)