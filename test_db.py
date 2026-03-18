import sqlite3
import os

# 检查 flight 数据库能否读取
db_path = "database/flights.db"

if os.path.exists(db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # 随便查一条数据
        cursor.execute("SELECT * FROM flights LIMIT 1;")
        rows = cursor.fetchall()
        
        if rows:
            print("✅ 成功！数据库连接正常，且有数据：")
            print(rows)
        else:
            print("⚠️ 警告：数据库连接成功但表是空的。")
        conn.close()
    except Exception as e:
        print(f"❌ 数据库报错: {e}")
else:
    print(f"❌ 找不到文件: {db_path}，请确认转换脚本是否执行成功。")