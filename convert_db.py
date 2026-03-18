import sqlite3
import pandas as pd
import os

# 设置 database 根目录
DB_ROOT = './database'

# 定义文件名映射关系：把复杂的 CSV 文件名映射成标准 DB 名
# 格式: "关键词": "生成的数据库名"
NAME_MAPPING = {
    "flight": "flights",        # clean_Flights_2022.csv -> flights.db
    "accommodation": "hotels",  # clean_accommodations_2022.csv -> hotels.db (通常代码里叫 hotels)
    "restaurant": "restaurants",# clean_restaurant_2022.csv -> restaurants.db
    "attraction": "attractions",# attractions.csv -> attractions.db
    "distance": "distance"      # distance.csv -> distance.db (如果有的话)
}

def convert_csv_to_db():
    print(f"📂 开始在 {DB_ROOT} 及其子文件夹中搜索 CSV 文件...")
    found_any = False

    # 递归遍历所有子文件夹
    for root, dirs, files in os.walk(DB_ROOT):
        for file in files:
            if file.endswith(".csv"):
                full_csv_path = os.path.join(root, file)
                file_lower = file.lower()
                
                # 判定这个 CSV 对应哪个数据库名
                target_db_name = None
                for key, mapped_name in NAME_MAPPING.items():
                    if key in file_lower:
                        target_db_name = mapped_name
                        break
                
                # 如果没匹配到常见名字，就用原文件名
                if not target_db_name:
                    target_db_name = file.replace('.csv', '')

                # 数据库生成在 database 根目录下，方便读取
                db_path = os.path.join(DB_ROOT, f"{target_db_name}.db")
                table_name = target_db_name # 表名通常和库名一致

                print(f"🔄 正在转换: {file} \n   -> 目标: {db_path} (表名: {table_name})")
                
                try:
                    conn = sqlite3.connect(db_path)
                    
                    # 分块读取，防止内存溢出
                    chunksize = 100000 
                    count = 0
                    # 注意：flights csv 可能有混合类型，设置 low_memory=False
                    for chunk in pd.read_csv(full_csv_path, chunksize=chunksize, low_memory=False):
                        # 清理列名（去除空格）
                        chunk.columns = chunk.columns.str.strip()
                        chunk.to_sql(table_name, conn, if_exists='append', index=False)
                        count += 1
                        print(f"     已处理 {count} 个块...", end='\r')
                    
                    print(f"\n✅ 成功生成: {target_db_name}.db")
                    conn.close()
                    found_any = True
                    
                except Exception as e:
                    print(f"\n❌ 转换 {file} 失败: {e}")

    if not found_any:
        print("❌ 未找到任何 CSV 文件，请检查路径是否正确。")
    else:
        print("\n🎉 所有转换完成！请检查 database 文件夹下的 .db 文件。")

if __name__ == "__main__":
    convert_csv_to_db()