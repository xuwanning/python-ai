# ① 基础镜像：带 Python 运行环境
FROM python:3.11-slim

# ② 容器内工作目录
WORKDIR /app

# ③ 先复制依赖文件，利用 Docker 缓存加速构建
COPY requirements.txt .

# ④ 构建镜像时安装依赖
RUN pip install --no-cache-dir -r requirements.txt

# ⑤ 复制应用代码
COPY app/ ./app/

# ⑥ 声明服务端口（文档作用，不自动映射到宿主机）
EXPOSE 8000

# ⑦ 容器启动时执行的命令
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
