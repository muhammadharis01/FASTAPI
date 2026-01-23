from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.middleware.timing import timing_middleware
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Issue Tracker API",
    description="This has been built for learning purposes",
    version="1.0.0"
)

app.middleware(timing_middleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(issues_router)
