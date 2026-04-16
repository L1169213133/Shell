#!/usr/bin/env python3
# 判断目录中具有读权限的文件
import os
import subprocess

def main():
    dire = input("请输入一个目录路径：")
    
    if os.path.isdir(dire):
        print(f"在目录 '{dire}' 中具有读权限的文件如下：")
        # 遍历目录下的所有条目
        for filename in os.listdir(dire):
            filepath = os.path.join(dire, filename)
            # 检查是否具有读权限
            if os.access(filepath, os.R_OK):
                print(f"{filename} can be read")
                # 使用 ls -l 显示详细信息（通过系统命令）
                try:
                    result = subprocess.run(['ls', '-l', filepath], 
                                          capture_output=True, text=True)
                    print(result.stdout.strip())
                except Exception as e:
                    print(f"执行 ls -l 时出错: {e}")
    else:
        print(f"错误：'{dire}' 不是一个有效的目录！")

if __name__ == "__main__":
    main()
