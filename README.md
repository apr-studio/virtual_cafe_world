# Virtual Café World

Virtual Café World 是一個咖啡店經營模擬專案，使用 React、Three.js、FastAPI 與 PostgreSQL。專案包含配方版本、原料成本、商品毛利計算及 PostgreSQL SQL 練習。

## 專案結構

```text
virtual_cafe_world/
├── backend/                 # FastAPI 與配方／成本服務
│   ├── main.py
│   ├── database.py
│   ├── recipe_service.py
│   └── tests/
├── frontend/                # React + TypeScript + Vite
│   └── src/
├── database/
│   ├── data/                # 建表與測試資料 SQL
│   ├── view/                # 查詢、視圖與交易練習
│   └── check/               # 結構檢查 SQL
└── README.md
```

## 環境需求

- Python 3.11 或以上
- Node.js 20 或以上
- PostgreSQL 14 或以上

## 快速開始

### 1. 設定資料庫環境變數

複製環境變數範本：

```bash
cp backend/.env.example backend/.env.local
```

編輯 `backend/.env.local`：

```dotenv
DB_ENV=development
DB_HOST=localhost
DB_PORT=5432
DB_NAME=virtual_cafe_world
DB_USER=postgres
DB_PASSWORD=your_password
```

請不要將 `.env.local` 提交到版本控制。

### 2. 啟動後端

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

API 文件：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- 健康檢查: http://localhost:8000/health

### 3. 啟動前端

```bash
cd frontend
npm install
npm run dev
```

前端預設位於 http://localhost:5173。

## 測試

執行後端測試：

```bash
cd backend
python -m unittest discover -s tests -v
```

執行前端型別檢查與正式建置：

```bash
cd frontend
npm run lint
npm run build
```

## PostgreSQL SQL

SQL 腳本依用途分為：

- `database/data/`：建表、更新配方及插入測試資料
- `database/view/`：成本查詢、配方效期、交易與效能練習
- `database/check/`：資料表、欄位與約束檔查

建議依檔案名稱順序執行 `database/data/` 腳本，再執行需要的查詢或檢查腳本。
