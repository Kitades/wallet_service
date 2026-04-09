import uvicorn
from fastapi import FastAPI
from fastapi.responses import ORJSONResponse
from starlette.middleware.cors import CORSMiddleware

from app.error import ErrorResponse
from app.routers import router

origins = ["*"]
SERVICE_NAME = "wallet_service"


def create_app() -> FastAPI:
    app = FastAPI(
        title=SERVICE_NAME,
        default_response_class=ORJSONResponse,
        responses={
            400: {"model": ErrorResponse},
            401: {"model": ErrorResponse},
            422: {"model": ErrorResponse},
            500: {"model": ErrorResponse},
        },
    )

    app.include_router(router)
    app.add_middleware(CORSMiddleware,
                       allow_origins=origins,
                       allow_credentials=True,
                       allow_methods=["*"],
                       allow_headers=["*"], )
    return app


app = create_app()
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000)

