import numpy as np
import pandas as pd
from jsonschema import ValidationError, validate


def _df_to_agent_dict(df: pd.DataFrame, max_rows: int = 10) -> dict:
    """将 stock_zh_a_hist_em 返回的 DataFrame 转为 agent 友好的 dict。"""
    if df is None or df.empty:
        return {"error": "empty dataframe", "row_count": 0, "records": []}

    tail = df.tail(max_rows)
    records = []
    for _, row in tail.iterrows():
        item = {}
        for col, val in row.items():
            if pd.isna(val):
                item[col] = None
            elif isinstance(val, np.integer):
                item[col] = int(val)
            elif isinstance(val, np.floating):
                f = float(val)
                item[col] = round(f, 4) if np.isfinite(f) else None
            elif isinstance(val, (pd.Timestamp,)):
                item[col] = val.strftime("%Y-%m-%d")
            else:
                item[col] = str(val)
        records.append(item)

    summary = {}
    # 必须同时确认三列都存在，否则 KeyError
    if {"日期", "收盘", "涨跌幅"}.issubset(df.columns):
        close_s = df["收盘"]
        chg_s = df["涨跌幅"]
        summary = {
            "start_date": pd.to_datetime(df["日期"].iloc[0]).strftime("%Y-%m-%d"),
            "end_date": pd.to_datetime(df["日期"].iloc[-1]).strftime("%Y-%m-%d"),
            "latest_close": round(float(close_s.iloc[-1]), 4),
            "max_close": round(float(close_s.max()), 4),
            "min_close": round(float(close_s.min()), 4),
            "avg_change_pct": round(float(chg_s.mean()), 2),
        }

    return {
        "row_count": len(df),
        "columns": df.columns.tolist(),
        "summary": summary,
        "records": records,
        "truncated": len(df) > max_rows,
    }


# def get_stock_history(
#     symbol: str,
#     start_date: str = "19700101",
#     end_date: str = "20500101",
#     adjust: str = "qfq",
#     max_rows: int = 10,
# ) -> dict:
#     """工具函数：获取 A 股历史日线并转为 agent 友好 dict。"""
#     import akshare as ak

#     df = ak.stock_zh_a_hist_em(
#         symbol=symbol,
#         period="daily",
#         start_date=start_date,
#         end_date=end_date,
#         adjust=adjust,
#     )
#     return _df_to_agent_dict(df, max_rows=max_rows)


def get_stock_history(
    symbol: str = "002594",
    start_date: str = "19700101",
    end_date: str = "20500101",
    adjust: str = "qfq",
    max_rows: int = 10,
) -> dict:
    """mock 数据：比亚迪 002594，2026-06-15 ~ 2026-06-22"""
    return {
        "row_count": 6,
        "columns": [
            "日期",
            "股票代码",
            "开盘",
            "收盘",
            "最高",
            "最低",
            "成交量",
            "成交额",
            "振幅",
            "涨跌幅",
            "涨跌额",
            "换手率",
        ],
        "summary": {
            "start_date": "2026-06-15",
            "end_date": "2026-06-22",
            "latest_close": 271.52,
            "max_close": 274.80,
            "min_close": 263.60,
            "avg_change_pct": 0.55,
        },
        "records": [
            {
                "日期": "2026-06-15",
                "股票代码": "002594",
                "开盘": 264.20,
                "收盘": 266.80,
                "最高": 267.50,
                "最低": 263.60,
                "成交量": 213400,
                "成交额": 5_688_700_000.00,
                "振幅": 1.48,
                "涨跌幅": 1.03,
                "涨跌额": 2.72,
                "换手率": 1.15,
            },
            {
                "日期": "2026-06-16",
                "股票代码": "002594",
                "开盘": 267.10,
                "收盘": 265.40,
                "最高": 268.20,
                "最低": 264.30,
                "成交量": 198700,
                "成交额": 5_276_300_000.00,
                "振幅": 1.46,
                "涨跌幅": -0.52,
                "涨跌额": -1.40,
                "换手率": 1.07,
            },
            {
                "日期": "2026-06-17",
                "股票代码": "002594",
                "开盘": 265.80,
                "收盘": 269.20,
                "最高": 270.10,
                "最低": 265.00,
                "成交量": 231500,
                "成交额": 6_228_400_000.00,
                "振幅": 1.92,
                "涨跌幅": 1.43,
                "涨跌额": 3.80,
                "换手率": 1.25,
            },
            {
                "日期": "2026-06-18",
                "股票代码": "002594",
                "开盘": 269.50,
                "收盘": 272.60,
                "最高": 273.40,
                "最低": 268.90,
                "成交量": 252300,
                "成交额": 6_871_900_000.00,
                "振幅": 1.67,
                "涨跌幅": 1.26,
                "涨跌额": 3.40,
                "换手率": 1.36,
            },
            {
                "日期": "2026-06-19",
                "股票代码": "002594",
                "开盘": 273.00,
                "收盘": 274.80,
                "最高": 275.90,
                "最低": 272.20,
                "成交量": 278600,
                "成交额": 7_650_200_000.00,
                "振幅": 1.35,
                "涨跌幅": 0.81,
                "涨跌额": 2.20,
                "换手率": 1.50,
            },
            {
                "日期": "2026-06-22",
                "股票代码": "002594",
                "开盘": 274.50,
                "收盘": 271.52,
                "最高": 275.30,
                "最低": 270.40,
                "成交量": 246900,
                "成交额": 6_728_500_000.00,
                "振幅": 1.78,
                "涨跌幅": -1.19,
                "涨跌额": -3.28,
                "换手率": 1.33,
            },
        ],
        "truncated": False,
        "is_mock": True,
    }


func_get_stock_history_schema = {  # 拼写已修正
    "type": "function",
    "function": {
        "name": "get_stock_history",
        "description": "获取A股个股历史日线行情，返回最近N条记录和摘要统计",
        "parameters": {
            "type": "object",
            "properties": {
                "symbol": {"type": "string", "description": "6位股票代码，如 002594"},
                "start_date": {"type": "string", "description": "开始日期 YYYYMMDD"},
                "end_date": {"type": "string", "description": "结束日期 YYYYMMDD"},
                "adjust": {
                    "type": "string",
                    "enum": ["qfq", "hfq", ""],
                    "default": "qfq",
                },
                "max_rows": {
                    "type": "integer",
                    "default": 10,
                    "description": "最多返回行数",
                },
            },
            "required": ["symbol"],
        },
    },
}


def _validate_args(schema: dict, args: dict) -> list[str]:
    """返回错误列表，空列表=通过。"""
    errors = []
    try:
        validate(instance=args, schema=schema["function"]["parameters"])
    except ValidationError as e:
        # 逐字段报错，比只报第一条更有用
        for err in sorted(e.context or [e], key=lambda x: list(x.path)):
            path = ".".join(map(str, err.path)) or "<root>"
            errors.append(f"{path}: {err.message}")
    return errors


tools_set = {"get_stock_history": get_stock_history}
tools_schema_map = {"get_stock_history": func_get_stock_history_schema}
tools_schema = tools_schema_map.values()


def handle_tool(name: str, args: dict):
    """分发调用 tool。"""
    if name not in tools_set:
        raise ValueError(f"未找到对应方法: {name}")
    # (a) schema 校验
    if errs := _validate_args(tools_schema_map[name], args):
        return {"error": "invalid args", "details": errs}
    return tools_set[name](**args)
