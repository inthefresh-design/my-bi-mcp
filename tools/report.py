import pandas as pd
import sys

async def generate_report(file_path: str) -> str:
    """CSV 또는 Excel 파일의 요약 리포트를 생성합니다.

    Args:
        file_path: 파일 경로 (CSV 또는 Excel)
    """
    try:
        if file_path.endswith(".csv"):
            df = pd.read_csv(file_path)
        elif file_path.endswith((".xlsx", ".xls")):
            df = pd.read_excel(file_path)
        else:
            return "지원하지 않는 파일 형식입니다."

        numeric_cols = df.select_dtypes(include="number").columns.tolist()
        categorical_cols = df.select_dtypes(exclude="number").columns.tolist()

        lines = []
        lines.append("=== BI 요약 리포트 ===\n")
        lines.append(f"총 행 수: {len(df)}")
        lines.append(f"총 컬럼 수: {len(df.columns)}")
        lines.append(f"숫자 컬럼: {numeric_cols}")
        lines.append(f"범주 컬럼: {categorical_cols}\n")

        if numeric_cols:
            lines.append("--- 숫자 컬럼 통계 ---")
            lines.append(df[numeric_cols].describe().to_string())

        if categorical_cols:
            lines.append("\n--- 범주 컬럼 빈도 (상위 3개) ---")
            for col in categorical_cols:
                top3 = df[col].value_counts().head(3)
                lines.append(f"\n[{col}]\n{top3.to_string()}")

        null_counts = df.isnull().sum()
        null_cols = null_counts[null_counts > 0]
        if not null_cols.empty:
            lines.append(f"\n--- 결측값 ---\n{null_cols.to_string()}")
        else:
            lines.append("\n결측값 없음")

        print(f"generate_report 실행됨: {file_path}", file=sys.stderr)
        return "\n".join(lines)

    except Exception as e:
        return f"오류 발생: {str(e)}"