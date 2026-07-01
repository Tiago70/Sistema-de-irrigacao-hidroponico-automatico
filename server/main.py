import asyncio
from dotenv import load_dotenv
load_dotenv()

from core.database import Base, engine
import models
Base.metadata.create_all(engine)

# cria dados iniciais no banco de dados
import seed

from fastapi import FastAPI, Request
import uvicorn

from core.lifespan import lifespan
from api import auth, sensors

from handlers.error_handler import error_handler

app = FastAPI(lifespan=lifespan)

# está ocorrendo um bug no starlette ao usr o handler de erros
# app.add_exception_handler(Exception, error_handler)

@app.middleware("http")
async def exception_middleware(request: Request, call_next):
    try:
        return await call_next(request)
    except Exception as exc:
        return error_handler(request, exc)

app.include_router(auth.router)
app.include_router(sensors.router)

if __name__ == "__main__":
    config = uvicorn.Config(app, host="0.0.0.0", port=666)
    server = uvicorn.Server(config)

    loop = asyncio.SelectorEventLoop()
    asyncio.set_event_loop(loop)

    try:
        print('servidor iniciando')
        loop.run_until_complete(server.serve())

    except KeyboardInterrupt:
        loop.close()
        print('servidor finalizado')