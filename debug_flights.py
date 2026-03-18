import sqlite3
import pandas as pd
from tools.flights.apis import Flights

# 1. 检查表名
db_path = "database/flights.db"
try:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print(f"🔎 数据库里的表名列表: {tables}")
    conn.close()
except Exception as e:
    print(f"❌ 数据库连接失败: {e}")

# 2. 测试工具类
try:
    print("🚀 正在初始化 Flights 工具...")
    # 这里模拟 test_travelplanner 的调用
    flight_tool = Flights() 
    # 测试查一条存在的航线（根据你的数据可能需要调整）
    res = flight_tool.run_check("New York", "London", "2022-01-01") # 随便写个日期测试连接
    print(f"✅ 工具运行结果: {res}")
except Exception as e:
    print(f"❌ 工具运行崩溃: {e}")