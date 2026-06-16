#!/usr/bin/env python3
"""
宏观经济数据查询工具
使用akshare获取中国经济数据
"""

import sys
import json
from datetime import date

def json_serial(obj):
    """JSON序列化处理日期等特殊类型"""
    if isinstance(obj, date):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")

def query_gdp():
    """查询GDP数据"""
    import akshare as ak
    try:
        gdp = ak.macro_china_gdp()
        return json.dumps(gdp.tail(20).to_dict('records'), ensure_ascii=False, indent=2, default=json_serial)
    except Exception as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)

def query_cpi():
    """查询CPI数据"""
    import akshare as ak
    try:
        cpi = ak.macro_china_cpi()
        return json.dumps(cpi.tail(12).to_dict('records'), ensure_ascii=False, indent=2, default=json_serial)
    except Exception as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)

def query_ppi():
    """查询PPI数据"""
    import akshare as ak
    try:
        data = ak.macro_china_cpi()
        return json.dumps(data.tail(12).to_dict('records'), ensure_ascii=False, indent=2, default=json_serial)
    except Exception as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)

def query_pmi():
    """查询PMI数据"""
    import akshare as ak
    try:
        # 制造业PMI
        pmi = ak.macro_china_pmi()
        # 非制造业PMI
        non_pmi = ak.macro_china_non_man_pmi()
        return json.dumps({
            "manufacturing_pmi": pmi.tail(12).to_dict('records'),
            "non_manufacturing_pmi": non_pmi.tail(12).to_dict('records')
        }, ensure_ascii=False, indent=2, default=json_serial)
    except Exception as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)

def query_money_supply():
    """查询货币供应量数据"""
    import akshare as ak
    try:
        m2 = ak.macro_china_supply_of_money()
        return json.dumps(m2.tail(12).to_dict('records'), ensure_ascii=False, indent=2, default=json_serial)
    except Exception as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)

def query_industrial_value_added():
    """查询工业增加值"""
    import akshare as ak
    try:
        iva = ak.macro_china_industrial_production_yoy()
        return json.dumps(iva.tail(12).to_dict('records'), ensure_ascii=False, indent=2, default=json_serial)
    except Exception as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)

def query_summary():
    """查询宏观经济数据摘要"""
    import akshare as ak
    try:
        cpi = ak.macro_china_cpi()
        pmi = ak.macro_china_pmi()
        gdp = ak.macro_china_gdp()
        m2 = ak.macro_china_supply_of_money()
        iva = ak.macro_china_industrial_production_yoy()

        return json.dumps({
            "latest_cpi": cpi.iloc[-1].to_dict() if len(cpi) > 0 else None,
            "latest_pmi": pmi.iloc[-1].to_dict() if len(pmi) > 0 else None,
            "latest_gdp": gdp.iloc[-1].to_dict() if len(gdp) > 0 else None,
            "latest_m2": m2.iloc[-1].to_dict() if len(m2) > 0 else None,
            "latest_industrial_value_added": iva.iloc[-1].to_dict() if len(iva) > 0 else None,
        }, ensure_ascii=False, indent=2, default=json_serial)
    except Exception as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)

# 主函数
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 query_macro_data.py <indicator>")
        print("Indicators: gdp, cpi, ppi, pmi, m2, industrial_value_added, iva, summary")
        sys.exit(1)

    indicator = sys.argv[1].lower()

    functions = {
        "gdp": query_gdp,
        "cpi": query_cpi,
        "ppi": query_ppi,
        "pmi": query_pmi,
        "m2": query_money_supply,
        "money_supply": query_money_supply,
        "industrial_value_added": query_industrial_value_added,
        "iva": query_industrial_value_added,
        "summary": query_summary,
    }

    if indicator in functions:
        print(functions[indicator]())
    else:
        print(f"Unknown indicator: {indicator}")
        print(f"Available indicators: {', '.join(functions.keys())}")
