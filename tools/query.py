import pandas as pd
import sys

async def query_data(file_path: str, column: str = "", value: str = "") -> str:
    """CSV 또는 Excel 파일을 조회합니다. column과 value로 필터링 가능합니다.

    Args:
        file_path: 파일 경로 (CSV 또는 Excel)
        column: 필터링할 컬럼명 (선택)
        value: 필터링할 값 (선택)
    """
    try:
        if file_path.endswith(".csv"):
            df = pd.read_csv(file_path)
        elif file_path.endswith((".xlsx", ".xls")):
            df = pd.read_excel(file_path)
        else:
            return "지원하지 않는 파일 형식입니다. CSV 또는 Excel 파일을 사용하세요."

        if column and value:
            if column not in df.columns:
                return f"'{column}' 컬럼이 존재하지 않습니다. 사용 가능한 컬럼: {list(df.columns)}"
            df = df[df[column].astype(str) == value]

        print(f"query_data 실행됨: {file_path}", file=sys.stderr)
        return df.to_string(index=False)

    except Exception as e:
        return f"오류 발생: {str(e)}"