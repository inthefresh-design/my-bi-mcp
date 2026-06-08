import pandas as pd
import sys

async def detect_anomaly(file_path: str, column: str, threshold: float = 2.0) -> str:
    """숫자 컬럼에서 이상값을 탐지합니다. (평균 ± threshold * 표준편차)

    Args:
        file_path: 파일 경로 (CSV 또는 Excel)
        column: 이상값을 탐지할 숫자 컬럼명
        threshold: 표준편차 배수 (기본값 2.0)
    """
    try:
        if file_path.endswith(".csv"):
            df = pd.read_csv(file_path)
        elif file_path.endswith((".xlsx", ".xls")):
            df = pd.read_excel(file_path)
        else:
            return "지원하지 않는 파일 형식입니다."

        if column not in df.columns:
            return f"'{column}' 컬럼이 존재하지 않습니다. 사용 가능한 컬럼: {list(df.columns)}"

        if not pd.api.types.is_numeric_dtype(df[column]):
            return f"'{column}'은 숫자 컬럼이 아닙니다."

        mean = df[column].mean()
        std = df[column].std()
        lower = mean - threshold * std
        upper = mean + threshold * std

        anomalies = df[(df[column] < lower) | (df[column] > upper)]

        print(f"detect_anomaly 실행됨: {file_path}, column={column}", file=sys.stderr)

        if anomalies.empty:
            return f"이상값 없음 (범위: {lower:.2f} ~ {upper:.2f})"

        return (
            f"이상값 탐지 결과\n"
            f"기준 범위: {lower:.2f} ~ {upper:.2f}\n"
            f"이상값 개수: {len(anomalies)}\n\n"
            f"{anomalies.to_string(index=False)}"
        )

    except Exception as e:
        return f"오류 발생: {str(e)}"