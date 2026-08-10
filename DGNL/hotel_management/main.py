
# MAIN 

from fastapi import FastAPI
from database import engine, Base


from routers.room_router import router as room_router
from routers.room_type_router import router as room_type_router

# Tạo các bảng trong Database (nếu chưa có)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-Commerce Management API",
    version="1.0.0"
)

app.include_router(room_router)
app.include_router(room_type_router)

@app.get("/")
def root():
    return {"message": "Welcome to E-Commerce API"}




