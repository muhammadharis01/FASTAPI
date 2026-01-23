"""
This is the middleware to measure the time for requrest processing,
This is just for the learning purposes.
"""

import time
from fastapi import Request

async def timing_middleware(request: Request, call_next):

    start_time = time.perf_counter()
    response = await call_next(request)
    response.headers["This-Request-Process-Time"] = f"{time.perf_counter() - start_time}s"
    return response