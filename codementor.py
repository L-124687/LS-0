#!/usr/bin/env python3
"""
CodeMentor - AI-Powered Smart Code Coach
基于 Xiaomi MiMo API 的智能代码教练
"""

import os
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from api.mimo_client import MiMoClient
from core.analyzer import CodeAnalyzer
from core.corrector import CodeCorrector
from core.optimizer import CodeOptimizer
from prompts.system_prompts import SYSTEM_PROMPTS


class CodeMentor:
    """CodeMentor 主类"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY")
        if not self.api_key:
            raise ValueError("请设置 MIMO_API_KEY 环境变量或传入 api_key 参数")
        
        self.client = MiMoClient(api_key=self.api_key)
        self.analyzer = CodeAnalyzer(self.client)
        self.corrector = CodeCorrector(self.client)
        self.optimizer = CodeOptimizer(self.client)
    
    def analyze(self, code: str, language: str = "python") -> str:
        """分析代码"""
        return self.analyzer.analyze(code, language)
    
    def correct(self, code: str, language: str = "python") -> str:
        """诊断并修复错误"""
        return self.corrector.correct(code, language)
    
    def optimize(self, code: str, language: str = "python") -> str:
        """优化代码"""
        return self.optimizer.optimize(code, language)
    
    def ask(self, question: str, code: str = None) -> str:
        """回答编程问题"""
        prompt = SYSTEM_PROMPTS["qa"].format(
            question=question,
            code=code or "（未提供代码）"
        )
        return self.client.chat(prompt)


def print_welcome():
    """打印欢迎信息"""
    print("=" * 50)
    print("  CodeMentor - AI 智能代码教练")
    print("  基于 Xiaomi MiMo V2.5 大模型")
    print("=" * 50)
    print()
    print("命令说明:")
    print("  /analyze <代码> - 分析代码")
    print("  /correct <代码> - 修复错误")
    print("  /optimize <代码> - 优化代码")
    print("  /ask <问题> - 提问")
    print("  /quit - 退出")
    print()


def main():
    """主函数"""
    print_welcome()
    
    try:
        mentor = CodeMentor()
    except ValueError as e:
        print(f"错误: {e}")
        print("请设置 MIMO_API_KEY 环境变量")
        sys.exit(1)
    
    print("准备就绪，请输入命令...")
    print()
    
    while True:
        try:
            user_input = input(">>> ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ["/quit", "/exit", "quit", "exit"]:
                print("再见！")
                break
            
            if user_input.startswith("/analyze "):
                code = user_input[9:]
                print("分析中...")
                result = mentor.analyze(code)
                print(f"\n{result}\n")
            
            elif user_input.startswith("/correct "):
                code = user_input[9:]
                print("诊断中...")
                result = mentor.correct(code)
                print(f"\n{result}\n")
            
            elif user_input.startswith("/optimize "):
                code = user_input[10:]
                print("优化中...")
                result = mentor.optimize(code)
                print(f"\n{result}\n")
            
            elif user_input.startswith("/ask "):
                question = user_input[5:]
                print("思考中...")
                result = mentor.ask(question)
                print(f"\n{result}\n")
            
            else:
                # 默认当作问题处理
                print("思考中...")
                result = mentor.ask(user_input)
                print(f"\n{result}\n")
        
        except KeyboardInterrupt:
            print("\n\n再见！")
            break
        except Exception as e:
            print(f"错误: {e}")


if __name__ == "__main__":
    main()
