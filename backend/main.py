
from fastapi import FastAPI

# 建立 FastAPI 應用程式
app = FastAPI(
    title="Virtual Café World API",
    description="3D 虛擬咖啡店經營模擬系統",
    version="0.1.0",
)


# 第一個測試 API
@app.get("/")
def read_root():
    return {
        "message": "Welcome to Virtual Café World!",
        "status": "running",
    }
