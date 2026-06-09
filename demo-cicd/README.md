# CI/CD 学习笔记

> 配套 Demo：`demo-docker` + `.github/workflows/ci.yml`

## 什么是 CI/CD

| 缩写 | 全称 | 做什么 |
|------|------|--------|
| **CI** | Continuous Integration | 代码一 push，自动安装依赖、跑测试 |
| **CD** | Continuous Delivery/Deployment | 测试通过后自动构建镜像、部署到环境 |

## 本 Demo 流水线

```
开发者 git push
       ↓
┌──────────────────┐
│ Job 1: test      │  pytest tests/     ← 质量门禁：测试失败 = 流水线红
└────────┬─────────┘
         │ 通过
         ↓
┌──────────────────┐
│ Job 2: docker-build │  docker build + curl /health  ← 验证可部署
└──────────────────┘
```

## 本地复现 CI（push 前自测）

```powershell
cd E:\code\python-ai\demo-docker
pip install -r requirements-dev.txt
pytest tests/ -v
```

## 推到 GitHub 启用

```powershell
cd E:\code\python-ai
git init
git add demo-docker .github/workflows
git commit -m "add CI/CD demo"
git branch -M main
git remote add origin https://github.com/你的用户名/python-ai.git
git push -u origin main
```

打开 GitHub 仓库 → **Actions** 标签页查看运行结果。

## 和药板项目的类比（面试用）

| CI/CD 概念 | 你的真实经历 |
|-----------|-------------|
| 质量门禁 | 训练侧 vs 部署侧一致性验证 |
| 自动化测试 | 上线前批量采图跑 OK/NG |
| 流水线 | push → test → build → deploy |
| 不达标不上线 | 一致性不过不发布 |

## 面试 1 分钟

> CI/CD 是持续集成和持续部署。我用 GitHub Actions 搭过最小流水线：push 后自动 pytest，通过后 docker build 并 curl 健康检查做冒烟。测试失败相当于质量门禁拦截。工业项目里我做过训练部署一致性验证和上线前批量测试，思路和 CI 的质量门禁一致，自动化流水线是我希望在平台岗深入的方向。

## 常见追问

**Q: Jenkins 和 GitHub Actions 区别？**  
都是 CI 工具。Actions 和 GitHub 集成好，YAML 配在仓库里；Jenkins 常自建服务器，插件多，企业里常见。

**Q: 测试失败会怎样？**  
Job 1 失败 → Job 2 不会跑（`needs: test`）→ 整个流水线失败，代码不应合并/部署。

**Q: 这和 Docker 什么关系？**  
CI 里可以跑测试；CD 阶段 often 用 Dockerfile 构建镜像再部署到服务器或 K8s。
