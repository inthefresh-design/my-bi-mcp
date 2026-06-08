# BI MCP Server

로컬 CSV/Excel 데이터를 Claude Desktop에서 직접 분석할 수 있는 MCP 서버입니다.
Power BI REST API 연동을 염두에 두고 설계된 프로토타입입니다.

## 기술 스택

- Python 3.11
- FastMCP (MCP Python SDK)
- pandas, matplotlib
- Claude Desktop (MCP Host)

## 도구 목록

| 도구 | 설명 |
|---|---|
| `query_data` | CSV/Excel 파일 조회 및 필터링 |
| `detect_anomaly` | 숫자 컬럼 이상값 탐지 (평균 ± N×표준편차) |
| `generate_report` | 데이터 요약 리포트 생성 |
| `visualize_data` | bar/line/pie 차트 이미지 생성 |

## 설치

```bash
conda create -n my-bi-mcp python=3.11
conda activate my-bi-mcp
pip install "mcp[cli]" pandas openpyxl matplotlib
```

## Claude Desktop 연결

`claude_desktop_config.json`에 추가:

```json
{
  "mcpServers": {
    "my-bi-server": {
      "command": "절대경로/python.exe",
      "args": ["절대경로/server.py"]
    }
  }
}
```

## 사용 예시

```
generate_report 도구로 data/sample.csv 분석해줘
detect_anomaly 도구로 data/sample.csv의 sales 컬럼 이상값 찾아줘
visualize_data 도구로 data/sample.csv에서 region x축, sales y축 bar 차트 만들어줘
```