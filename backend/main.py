
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# 建立 FastAPI 應用程式
app = FastAPI(
    title="Virtual Café World API",
    description="3D 虛擬咖啡店經營模擬系統",
    version="0.1.0",
)

# 限制瀏覽器只允許本機 Vite 開發伺服器呼叫 API。
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 第一個測試 API
@app.get("/")
def read_root():
    """回傳 API 啟動狀態供前端或監控檢查。"""
    return {
        "message": "Welcome to Virtual Café World!",
        "status": "running",
    }


@app.get("/health")
def health_check():
    """提供簡單的服務存活檢查端點。"""
    return {"status": "ok"}
