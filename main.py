from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.category import router as category_router
from app.api.v1.author import router as author_router
from app.api.v1.course import router as course_router
from app.api.v1.video import router as video_router
from app.api.v1.comment import router as comment_router

app = FastAPI(
    title="Online Course API",
    version="1.0.0"
)

# CORS sozlamalari (agar frontend bog'lanmoqchi bo'lsa)
origins = [
    "http://localhost",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routerni ulash
app.include_router(category_router, prefix="/api/v1/categories", tags=["Categories"])
app.include_router(author_router, prefix="/api/v1/authors", tags=["Authors"])
app.include_router(course_router, prefix="/api/v1/courses", tags=["Courses"])
app.include_router(video_router, prefix="/api/v1/videos", tags=["Videos"])
app.include_router(comment_router, prefix="/api/v1/comments", tags=["Comments"])
