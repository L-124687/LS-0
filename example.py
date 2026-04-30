#!/usr/bin/env python3
"""
CodeMentor 使用示例
演示如何使用 MiMo API 进行代码分析、纠错、优化
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

from codementor import CodeMentor


def demo():
    """演示 CodeMentor 的各种功能"""
    
    # 初始化（会自动从环境变量读取 API Key）
    mentor = CodeMentor()
    
    # 示例代码
    sample_code = """
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

for i in range(10):
    print(f"F({i}) = {fibonacci(i)}")
"""
    
    print("=" * 50)
    print("CodeMentor 功能演示")
    print("=" * 50)
    
    # 1. 代码分析
    print("\n【1. 代码分析】")
    result = mentor.analyze(sample_code)
    print(result)
    
    # 2. 错误修复演示
    print("\n【2. 错误诊断】")
    buggy_code = """
def divide(a, b):
    return a / b

result = divide(10, 0)
print(result)
"""
    result = mentor.correct(buggy_code)
    print(result)
    
    # 3. 代码优化演示
    print("\n【3. 代码优化】")
    result = mentor.optimize(sample_code)
    print(result)
    
    # 4. 编程问答
    print("\n【4. 编程问答】")
    result = mentor.ask("什么是递归？什么时候应该使用递归？")
    print(result)


def simple_demo():
    """简化演示：直接传入代码字符串"""
    mentor = CodeMentor()
    
    # 直接分析代码
    code = 'print("Hello, World!")'
    
    print("\n【代码分析示例】")
    result = mentor.analyze(code)
    print(result)


if __name__ == "__main__":
    demo()
