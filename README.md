# API 自动化测试框架（Python + requests + Jenkins）

本项目用于“AI-Powered Personalized Learning Platform”后端 API 的接口自动化测试，采用分层架构设计，支持 Jenkins 持续集成。

## 目录结构

```
Api-Automated-test-powered-by-requests-Python-/
├─ api/                # 业务接口层（接口对象封装）
├─ core/               # 请求封装、通用断言
├─ config/             # 配置
├─ data/               # 测试数据
├─ tests/              # 用例
├─ utils/              # 工具
├─ reports/            # 报告输出
├─ logs/               # 日志输出
├─ scripts/            # 运行脚本
├─ requirements.txt
├─ pytest.ini
└─ Jenkinsfile
```

## 运行前准备

1. 启动后端服务（默认 `http://127.0.0.1:8000`）
2. 安装依赖

```bash
pip install -r requirements.txt
```

## 配置说明

`config/config.ini`：
- `base_url`：接口地址
- `request_timeout`：请求超时

支持环境变量覆盖：
- `API_BASE_URL`
- `API_TIMEOUT`
- `API_LOG_LEVEL`
- `API_LOG_FILE`
- `DB_URL`

## 运行测试

```bash
pytest --junitxml=reports/junit.xml --html=reports/report.html --self-contained-html
```

或使用脚本：

```bash
./scripts/run_local.sh
```

或使用测试执行器（推荐，统一生成 Allure/HTML/JUnit）： 

```bash
python run_tests.py
```

## 外部依赖接口测试（可选）

以下接口依赖外部服务（OpenAI/OpenRouter/Stability/SemanticScholar）：
- `/summary/generate`
- `/chatgpt/chat`
- `/image/generate`
- `/audio/transcribe`
- `/ai/text-tools`
- `/ai/image-gen`
- `/research/search`

默认跳过，需要设置环境变量：

```bash
RUN_EXTERNAL=1 pytest
```

如果执行音频转写，请额外设置：

```bash
AUDIO_SAMPLE_PATH=/path/to/audio.mp3 RUN_EXTERNAL=1 pytest
```

## 安全性测试（可选）

包含 SQL 注入、XSS 等安全测试用例，默认跳过，启用方式：

```bash
RUN_SECURITY=1 pytest
```

## 数据库断言（可选）

如果需要直接校验数据库，配置 `DB_URL`：

```bash
DB_URL=sqlite:////Users/miao/Documents/AI-Powered Personalized Learning Platform Using Large Language Models (LLM)/JZ1/backend/dev.db pytest -m db
```

也支持：
```bash
DB_URL=sqlite+aiosqlite:////Users/miao/Documents/AI-Powered Personalized Learning Platform Using Large Language Models (LLM)/JZ1/backend/dev.db pytest -m db
```

> DB 用例默认跳过，只有设置了 `DB_URL` 才会执行。

可选的数据库用例注入（SQL 种子）：

```bash
DB_URL=sqlite:////path/to/dev.db DB_SEED_FILE=./data/db_seed.sql pytest
```

## Allure 报告

默认生成 Allure 结果到 `reports/allure-results/`。
若本机安装了 Allure CLI，会自动生成 `reports/allure-report/`。

安装 Allure CLI 参考：
```bash
brew install allure
```

生成报告（CLI 已安装）：
```bash
allure generate reports/allure-results -o reports/allure-report --clean
```
## Jenkins 集成

直接使用根目录 `Jenkinsfile`，Pipeline 会：
- 创建虚拟环境
- 安装依赖
- 执行 pytest
- 归档报告与日志

---

如需扩展更多接口/用例，请在 `api/` 与 `data/` 中新增对应模块，然后在 `tests/` 中编写用例即可。
