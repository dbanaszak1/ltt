from fastapi import APIRouter, FastAPI

from app.api.controllers.course_controller import course_router
from app.api.controllers.results_controller import results_router
from app.api.middleware.profile import profile_middleware
from app.constants.app import API_PREFIX
from app.utils.error_handlers import app_exception_handler, general_exception_handler
from app.utils.exceptions.exceptions import AppException
from app.utils.logger_config import setup_logging

setup_logging()


def create_app() -> FastAPI:
    application = FastAPI(
        title="LTT API", docs_url=f"{API_PREFIX}/docs", openapi_url=f"{API_PREFIX}/openapi.json", redoc_url=None
    )
    application.add_exception_handler(AppException, app_exception_handler)
    application.add_exception_handler(Exception, general_exception_handler)
    application.middleware("http")(profile_middleware)

    api_v1_router = APIRouter(prefix=API_PREFIX)
    api_v1_router.include_router(course_router)
    api_v1_router.include_router(results_router)
    application.include_router(api_v1_router)
    return application


app = create_app()


@app.get("/health")
def health():
    return {"status": "ok"}
