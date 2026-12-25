# LungDrug AI v0.1 — 肺腺癌靶点发现系统

这是一个可运行的软件起步工程。当前版本实现：
- FastAPI 服务与健康检查
- PostgreSQL 数据库配置（本地开发可使用 SQLite）
- 项目创建与查询 API
- LangGraph 研发工作流骨架
- 结构化的证据记录与“预测/实验”证据分层
- Docker Compose 开发环境

**科学边界：** v0.1 不会伪造靶点排名、药物活性或实验结果。未接入并验证真实数据适配器时，工作流会明确标记为 `pending_data`。

## 1. 启动

需要 Python 3.11+。

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

打开：
- API 文档：http://127.0.0.1:8000/docs
- 健康检查：http://127.0.0.1:8000/health

默认使用 SQLite。若要使用 Docker PostgreSQL：
```bash
docker compose up -d db
```
然后在 `.env` 中设置：
`DATABASE_URL=postgresql+psycopg://lungdrug:lungdrug_dev_only@localhost:5432/lungdrug`

## 2. 创建项目

```bash
curl -X POST http://127.0.0.1:8000/api/projects \
  -H "Content-Type: application/json" \
  -d '{"name":"LUAD discovery pilot","disease":"lung adenocarcinoma","description":"公开数据驱动的靶点发现可行性研究"}'
```

列出项目：
```bash
curl http://127.0.0.1:8000/api/projects
```

启动工作流：
```bash
curl -X POST http://127.0.0.1:8000/api/projects/1/run-target-discovery
```

## 3. 当前工作流状态

v0.1 只完成工作流骨架和数据契约：
1. 项目输入检查
2. 文献证据任务登记（待接入 PubMed/Europe PMC）
3. 组学分析任务登记（待接入 GDC/DepMap/GEO）
4. 靶点证据整合占位
5. 独立审查占位

不会在没有数据的情况下输出“发现了某个新靶点”。下一步应先实现公开数据下载、版本记录、质量控制和可复现分析。

## 4. 目录

```text
app/
  main.py
  config.py
  database.py
  models.py
  schemas.py
  workflows/target_discovery.py
  services/project_service.py
tests/
```

## 5. 下一步开发顺序

- [ ] PubMed/Europe PMC 文献元数据适配器
- [ ] GDC/TCGA LUAD 数据适配器
- [ ] DepMap 数据版本与下载清单
- [ ] 组学分析流水线与独立验证集
- [ ] 靶点证据模型（支持/反对证据并存）
- [ ] 人工审查与报告导出
- [ ] 分子设计与虚拟筛选模块（后续阶段）

## 6. 重要说明

本软件是科研辅助工具，不用于诊断、治疗建议或患者用药决策。任何计算预测都不是药效证明。实验研究须由具备资质的机构按伦理、质量和安全规范开展。
