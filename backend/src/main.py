import sys
from pathlib import Path
from redis_service.middleware import RedisSessionMiddleware
from core.lifespan import lifespan
from fastapi.middleware.cors import CORSMiddleware
from core.settings import settings

sys.path.append(str(Path(__file__).resolve().parent))

import uvicorn
from fastapi import FastAPI
from core.routers import api_router

app = FastAPI(root_path="/api", lifespan=lifespan)

app.include_router(api_router)
app.add_middleware(RedisSessionMiddleware)

# Set all CORS enabled origins
if settings.all_cors_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.all_cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
