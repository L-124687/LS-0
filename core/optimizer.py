#!/usr/bin/env python3
"""
CodeOptimizer - 代码优化器
使用 MiMo API 提供代码优化和重构建议
"""

from api.mimo_client import MiMoClient
from prompts.system_prompts import SYSTEM_PROMPTS


class CodeOptimizer:
    """代码优化器"""
    
    def __init__(self, client: MiMoClient):
        self.client = client
    
    def optimize(self, code: str, language: str = "python") -> str:
        """
        优化代码性能
        
        Args:
            code: 待优化的代码
            language: 编程语言
        
        Returns:
            优化建议及优化后的代码
        """
        prompt = SYSTEM_PROMPTS["optimize"].format(
            language=language,
            code=code
        )
        return self.client.chat(prompt)
    
    def refactor(self, code: str, language: str = "python") -> str:
        """
        重构代码
        
        Args:
            code: 待重构的代码
            language: 编程语言
        
        Returns:
            重构建议及重构后的代码
        """
        prompt = SYSTEM_PROMPTS["refactor"].format(
            language=language,
            code=code
        )
        return self.client.chat(prompt)
    
    def generate_tests(self, code: str, language: str = "python") -> str:
        """
        生成测试用例
        
        Args:
            code: 待测试的代码
            language: 编程语言
        
        Returns:
            测试用例代码
        """
        prompt = SYSTEM_PROMPTS["generate_tests"].format(
            language=language,
            code=code
        )
        return self.client.chat(prompt)
