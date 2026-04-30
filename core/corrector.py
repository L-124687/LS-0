#!/usr/bin/env python3
"""
CodeCorrector - 错误修复器
使用 MiMo API 自动诊断并修复代码错误
"""

from api.mimo_client import MiMoClient
from prompts.system_prompts import SYSTEM_PROMPTS


class CodeCorrector:
    """错误修复器"""
    
    def __init__(self, client: MiMoClient):
        self.client = client
    
    def correct(self, code: str, language: str = "python") -> str:
        """
        诊断并修复代码错误
        
        Args:
            code: 待修复的代码
            language: 编程语言
        
        Returns:
            修复后的代码及说明
        """
        prompt = SYSTEM_PROMPTS["correct"].format(
            language=language,
            code=code
        )
        return self.client.chat(prompt)
    
    def find_bugs(self, code: str, language: str = "python") -> str:
        """
        查找潜在 bug
        
        Args:
            code: 待检查的代码
            language: 编程语言
        
        Returns:
            Bug 列表及修复建议
        """
        prompt = SYSTEM_PROMPTS["find_bugs"].format(
            language=language,
            code=code
        )
        return self.client.chat(prompt)
