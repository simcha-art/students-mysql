from fastapi import FastAPI, HTTPException, exception_handlers, Request
from fastapi.responses import JSONResponse
from logs.logger_config import logger
from contextlib import asynccontextmanager
from db import db_conn
from mysql.connector import Error as MYSQL_ERROR
from student_service import router as student_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("servers startup...")

    yield

    db_conn.conn.close()
    logger.info("connection closed")

app = FastAPI(lifespan=lifespan)

@app.exception_handler(HTTPException)
def http_exception(req: Request, e: HTTPException):
    logger.error(f"url: {req.url}, exception_code: {e.status_code}, exception_message: {e.detail}")
    return JSONResponse(
        status_code=e.status_code,
        content={"detail": e.detail}
    )


@app.exception_handler(MYSQL_ERROR)
def sql_exceptions(req: Request, e: MYSQL_ERROR):
    logger.error(f"url: {req.url}, exception_code: {e.errno}, exception_message: {e.msg}")
    if e.errno in [1048, 1062, 1406, 1366, 1054]:
        raise HTTPException(422, e.msg)
    else:
        return JSONResponse(status_code=e.errno, content={"detail": e.msg})



app.include_router(student_router, prefix="/students", tags=["students"])