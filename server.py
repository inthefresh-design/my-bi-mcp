from mcp.server.fastmcp import FastMCP
from tools.query import query_data
from tools.anomaly import detect_anomaly
from tools.report import generate_report
from tools.visualize import visualize_data

mcp = FastMCP("my-bi-server")

mcp.tool()(query_data)
mcp.tool()(detect_anomaly)
mcp.tool()(generate_report)
mcp.tool()(visualize_data)

def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()