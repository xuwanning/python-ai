# FastAPI 检测服务 Demo + CI/CD

最小 FastAPI 服务，配套 Docker 与 GitHub Actions 流水线。

## 本地运行

```powershell
cd E:\code\python-ai\demo-docker
pip install -r requirements-dev.txt
uvicorn app.main:app --reload --port 8000
# http://localhost:8000/health
```

## 本地测试（CI 同款）

```powershell
pytest tests/ -v
```

## Docker

```powershell
docker build -t detect-demo .
docker run -d -p 8000:8000 --name detect-demo detect-demo
curl http://localhost:8000/health
```

## CI/CD 流水线说明

配置文件：仓库根目录 `.github/workflows/ci.yml`

```
git push
    ↓
Job 1: test          pip install → pytest（质量门禁：测试不过不过线）
    ↓ 通过
Job 2: docker-build  docker build → 启动容器 → curl /health（验证镜像可部署）
```

| 阶段 | 做什么 | 对应概念 |
|------|--------|----------|
| CI | push 后自动 pytest | 持续集成 |
| CD 前置 | 测试通过后构建镜像并冒烟 | 持续交付/部署前验证 |

## 推到 GitHub 启用 Actions

```powershell
cd E:\code\python-ai
git init
git add demo-docker .github/workflows
git commit -m "add CI/CD demo"
git remote add origin https://github.com/你的用户名/python-ai.git
git push -u origin main
```

推送后在 GitHub 仓库 **Actions** 页查看流水线运行结果。

## 面试 1 分钟

> CI/CD 是代码提交后自动构建、测试、部署。我搭过 GitHub Actions 流水线：push 触发 pytest，测试通过后 docker build 并 curl 健康检查，相当于质量门禁。药板项目里训练侧和部署侧一致性验证也是类似思想——不达标不上线。
