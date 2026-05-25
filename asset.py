# IDC 服务器资产统计脚本
import sys
import os
sys.stdout.reconfigure(encoding="utf-8")

# 获取脚本所在目录，确保不管从哪运行都能找到 servers.txt
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

# 1. 打开文件，读取每一行
with open("servers.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# 2. 统计每种型号的数量
model_count = {}  # 空字典，用来存 型号 -> 数量

for line in lines:
    line = line.strip()  # 去掉换行符和首尾空格
    if not line:         # 跳过空行
        continue
    parts = line.split(",")        # 用逗号切分：IP, 型号, 机柜
    model = parts[1]               # 第二部分是型号
    if model in model_count:
        model_count[model] += 1    # 已有这个型号，数量+1
    else:
        model_count[model] = 1     # 第一次遇到，数量设为1

# 3. 输出结果
print("=" * 40)
print("IDC 服务器资产统计")
print("=" * 40)
print(f"总服务器数：{len(lines)} 台\n")

for model, count in model_count.items():
    print(f"  {model}：{count} 台")

print("\n明细：")
for line in lines:
    line = line.strip()
    if not line:
        continue
    ip, model, rack = line.split(",")
    print(f"  IP: {ip:<18} 型号: {model:<18} 机柜: {rack}")
