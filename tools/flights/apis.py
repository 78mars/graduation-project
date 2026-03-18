import pandas as pd
from pandas import DataFrame
from typing import Optional
from utils.func import extract_before_parenthesis
from z3 import *
import numpy as np
import copy
import sqlite3
import os

class Flights:

    def __init__(self, path="database/flights.db"):
        # 【关键修改】指向 .db 文件
        self.path = path 
        
        # 【关键修改】不再读取 CSV 到 self.data，而是检查数据库是否存在
        if not os.path.exists(self.path):
            # 如果你之前没有运行 convert_db.py，这里会报错
            raise FileNotFoundError(f"❌ 找不到数据库文件: {self.path}。请确认文件路径或运行 convert_db.py！")

        print(f"Flights API loaded. (Connected to {self.path})")
        
        # --- 保持原有的 Z3 逻辑不变 ---
        List = Datatype('List')
        List.declare('cons', ('car', RealSort()), ('cdr', List))
        List.declare('nil')
        self.List = List.create()
        self.cons = self.List.cons
        self.car  = self.List.car
        self.cdr  = self.List.cdr
        self.nil  = self.List.nil

    # --- 辅助函数：执行 SQL 查询并返回 DataFrame ---
    def _query_db(self, sql, params=()):
        conn = sqlite3.connect(self.path)
        try:
            # 使用 pandas 读取 sql 结果，格式和原来保持一致
            df = pd.read_sql_query(sql, conn, params=params)
        except Exception as e:
            print(f"SQL Error: {e}")
            df = pd.DataFrame() # 出错返回空表
        finally:
            conn.close()
        return df

    def load_db(self):
        # 原版是重新读 CSV，现在不需要做任何事
        print("DB loading handled via SQLite connection.")

    def run_check(self, origin, destination, departure_date):
        # 修改: 使用 SQL 查询计数
        sql = """
        SELECT count(*) as cnt FROM flights 
        WHERE OriginCityName = ? AND DestCityName = ? AND FlightDate = ?
        """
        # 注意：这里假设你的表名是 flights
        df = self._query_db(sql, params=(origin, destination, departure_date))
        if df.empty:
            count = 0
        else:
            count = df['cnt'][0]
        
        if count == 0:
            return "There is no flight from {} to {} on {}.".format(origin, destination, departure_date)
        else:
            return "Flight exists from {} to {} on {}.".format(origin, destination, departure_date)
    
    def run_search(self, origin, departure_date):
        # 修改: SQL 查询
        sql = "SELECT DISTINCT DestCityName FROM flights WHERE OriginCityName = ? AND FlightDate = ?"
        df = self._query_db(sql, params=(origin, departure_date))
        
        if len(df) > 0:
            return np.unique(np.array(df['DestCityName']))
        else:
            return "There is no flight from {} on {}.".format(origin, departure_date)
        
    def run(self, origin: str, destination: str, departure_date: str) -> DataFrame:
        """Search for flights by origin, destination, and departure date."""
        sql = "SELECT * FROM flights WHERE OriginCityName = ? AND DestCityName = ? AND FlightDate = ?"
        results = self._query_db(sql, params=(origin, destination, departure_date))
        
        if len(results) == 0:
            return "There is no flight from {} to {} on {}.".format(origin, destination, departure_date)
        return results

    def run_for_all_cities_and_dates(self, origin: str, all_cities: list, cities_list: list, departure_dates: list):
        """保持原有 Z3 逻辑，但内部循环改为 SQL 查询"""
        def convert_time(times):
            output = []
            for time in times:
                try:
                    # 增加 str() 转换，防止 float 类型导致 split 报错
                    hour = str(time).split(':')[0]
                    minute = str(time).split(':')[1]
                    time_float = int(hour) + float(minute)/60
                    output.append(time_float)
                except:
                    output.append(0.0)
            return output

        cities = copy.deepcopy(cities_list)
        cities.insert(0, origin)
        all_cities_copy = copy.deepcopy(all_cities)
        all_cities_copy.insert(0, origin)
        
        results = Array('flights', IntSort(), IntSort(), IntSort(), IntSort(), ArraySort(IntSort(), RealSort())) 
        
        # 连接数据库一次，避免循环内频繁开关连接
        conn = sqlite3.connect(self.path)
        
        for i, ori in enumerate(cities):
            if i != len(cities)-1:
                destination = cities[i+1]
            else:
                destination = cities[0]
            
            for d, departure_date in enumerate(departure_dates):
                # 关键修改：循环内查库
                sql = "SELECT * FROM flights WHERE OriginCityName = ? AND DestCityName = ? AND FlightDate = ?"
                result_df = pd.read_sql_query(sql, conn, params=(ori, destination, departure_date))
                
                # --- 下面是原本的 Z3 填充逻辑，完全保持不动 ---
                if len(result_df) != 0:
                    price = Array('Price', IntSort(), RealSort())
                    depTime = Array('DepTime', IntSort(), RealSort())
                    arrTime = Array('ArrTime', IntSort(), RealSort())
                    length = Array('Length', IntSort(), RealSort())
                    
                    DepTime_vals = convert_time(result_df['DepTime'].values)
                    ArrTime_vals = convert_time(result_df['ArrTime'].values)
                    prices_vals = result_df['Price'].values
                    
                    rows_count = len(result_df)
                    length = Store(length, 0, rows_count)
                    
                    for index in range(rows_count):
                        price = Store(price, index, float(prices_vals[index])) 
                        depTime = Store(depTime, index, DepTime_vals[index])
                        arrTime = Store(arrTime, index, ArrTime_vals[index])
                    
                    ori_idx = all_cities_copy.index(ori)
                    dest_idx = all_cities_copy.index(destination)
                    
                    results = Store(results, ori_idx, dest_idx, d, 0, price)
                    results = Store(results, ori_idx, dest_idx, d, 1, depTime)
                    results = Store(results, ori_idx, dest_idx, d, 2, arrTime)
                    results = Store(results, ori_idx, dest_idx, d, 3, length)
                else:
                    length = Array('Length', IntSort(), RealSort())
                    length = Store(length, 0, -1)
                    ori_idx = all_cities_copy.index(ori)
                    dest_idx = all_cities_copy.index(destination)
                    results = Store(results, ori_idx, dest_idx, d, 3, length)
        
        conn.close()
        return results

    # --- 下面的辅助函数保持原样 ---
    def get_info(self, info, i, j, d, key):
        element = ['Price', 'DepTime', 'ArrTime', 'Length']
        if type(i) == str and type(j) == str:
            i = 0
            j = 1
        elif type(i) == str:
            i = 0
            j += 1
        elif type(j) == str:
            j = 0
            i += 1
        else:
            i += 1
            j += 1
        info_key = Select(info, i, j, d, element.index(key))
        info_length = Select(info, i, j, d, 3)
        length = Select(info_length, 0)
        return info_key, length

    def get_info_for_index(self, price_list, index):
        return Select(price_list, index)
    
    def run_for_annotation(self, origin: str, destination: str, departure_date: str) -> DataFrame:
        # 修改: 适配 SQL
        ori_clean = extract_before_parenthesis(origin)
        dest_clean = extract_before_parenthesis(destination)
        
        sql = "SELECT * FROM flights WHERE OriginCityName = ? AND DestCityName = ? AND FlightDate = ?"
        results = self._query_db(sql, params=(ori_clean, dest_clean, departure_date))
        
        return results.to_string(index=False)

    def get_city_set(self):
        # 修改: SQL 获取所有城市，去重
        conn = sqlite3.connect(self.path)
        # 获取 OriginCityName 和 DestCityName 的并集
        try:
            df = pd.read_sql_query("SELECT DISTINCT OriginCityName FROM flights UNION SELECT DISTINCT DestCityName FROM flights", conn)
            city_set = set(df.iloc[:, 0].tolist())
        except:
             city_set = set()
        finally:
            conn.close()
        return city_set