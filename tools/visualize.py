import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import sys
import os

matplotlib.rcParams['font.family'] = 'Malgun Gothic'
matplotlib.rcParams['axes.unicode_minus'] = False

async def visualize_data(file_path: str, chart_type: str, x_column: str, y_column: str) -> str:
    """CSV 또는 Excel 파일로 차트를 생성하고 이미지로 저장합니다.

    Args:
        file_path: 파일 경로 (CSV 또는 Excel)
        chart_type: 차트 종류 (bar, line, pie)
        x_column: X축 컬럼명
        y_column: Y축 컬럼명 (숫자)
    """
    try:
        if file_path.endswith(".csv"):
            df = pd.read_csv(file_path)
        elif file_path.endswith((".xlsx", ".xls")):
            df = pd.read_excel(file_path)
        else:
            return "지원하지 않는 파일 형식입니다."

        if x_column not in df.columns:
            return f"'{x_column}' 컬럼이 없습니다. 사용 가능: {list(df.columns)}"
        if y_column not in df.columns:
            return f"'{y_column}' 컬럼이 없습니다. 사용 가능: {list(df.columns)}"

        fig, ax = plt.subplots(figsize=(10, 6))

        if chart_type == "bar":
            grouped = df.groupby(x_column)[y_column].sum()
            grouped.plot(kind="bar", ax=ax, color="steelblue")
            ax.set_xlabel(x_column)
            ax.set_ylabel(y_column)
        elif chart_type == "line":
            df.plot(x=x_column, y=y_column, kind="line", ax=ax, color="steelblue")
        elif chart_type == "pie":
            grouped = df.groupby(x_column)[y_column].sum()
            grouped.plot(kind="pie", ax=ax, autopct="%1.1f%%")
        else:
            return "지원하지 않는 차트 종류입니다. bar, line, pie 중 선택하세요."

        ax.set_title(f"{x_column} vs {y_column} ({chart_type})")
        plt.tight_layout()

        output_dir = os.path.dirname(file_path)
        output_path = os.path.join(output_dir, f"chart_{x_column}_{y_column}_{chart_type}.png")
        plt.savefig(output_path)
        plt.close()

        print(f"visualize_data 실행됨: {output_path}", file=sys.stderr)
        return f"차트 저장 완료: {output_path}"

    except Exception as e:
        return f"오류 발생: {str(e)}"