from fastapi import FastAPI

from src.modules.users.routes import auth_router

app = FastAPI(
    title="thinking in fastapi",
    description="",
    version="v1",
    license_info={"name": "MIT License", "url": "https://opensource.org/license/mit"},
)

app.include_router(auth_router, prefix=f"/api/v1/auth", tags=["Auth"])
