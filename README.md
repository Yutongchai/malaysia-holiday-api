# 马来西亚假期 API

按州查询公共假期和工作日。**不是政府官方数据源。**

## 运行

```bash
python3 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements-dev.txt
```

```bash
.venv/bin/uvicorn app.main:app --reload
```

打开 http://127.0.0.1:8000/docs 可以直接在网页上试。

## 接口

| 路径 | 用途 |
|---|---|
| `/states` | 州代码列表 |
| `/holidays?state=KUL&year=2027&month=3` | 某年（或某月）的假期 |
| `/check?state=KTN&date=2027-07-02` | 某天是不是周末、假期、工作日 |
| `/workdays?state=SGR&start=2027-01-01&end=2027-01-31` | 区间内的工作日数（含首尾） |
| `/workdays/add?state=KUL&date=2027-03-09&days=1` | 往后（负数则往前）数几个工作日 |

任何网站的前端都可以直接调用（已开启 CORS，仅 GET）。

支持 2015 到 2030 年。`estimated: true` 表示日期是推算的。

## 部署（Vercel）

在 https://vercel.com/new 用 GitHub 登录，导入这个仓库，直接点 Deploy，不用改设置。之后每次推送到 `main` 都会自动重新部署。Vercel 免费的 Hobby 方案只限非商业用途。

## 测试

```bash
.venv/bin/python -m pytest
```

## 数据

来自 Python 包 [`holidays`](https://pypi.org/project/holidays/) 0.111，它注明核对过官方的 2027 年假期表。
`tests/google_2027.py` 用 Google 日历的马来西亚假期做第二来源对比。

已知差异和限制：

- 2027-05-18（哈芝节第二天）：本 API 包含吉打和玻璃市，Google 日历没列这两州。上线前请对照官方名单确认。
- Google 日历把伊斯兰历的日期标为暂定，可能随官方公布而变动。
- 政府临时宣布的假期不会自动出现，要升级 `holidays` 包才有。
