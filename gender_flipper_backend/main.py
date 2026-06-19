from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from routers import routes

app = FastAPI()
app.include_router(routes.router)

