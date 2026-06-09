from fastapi import FastAPI

app = FastAPI(title="检测服务 Demo")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/start")
def start():
    return {"message": "检测已启动"}


@app.get("/state")
def state():
    return {"running": True}
