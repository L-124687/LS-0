#!/usr/bin/env python3
"""
CodeAnalyzer - 代码分析器
使用 MiMo API 分析代码逻辑、风格、潜在问题
"""

from typing import Optional
from api.mimo_client import MiMoClient
from prompts.system_prompts import SYSTEM_PROMPTS


class CodeAnalyzer:
    """代码分析器"""
    
    def __init__(self, client: MiMoClient):
        self.client = client
    
    def analyze(self, code: str, language: str = "python") -> str:
        """
        分析代码
        
        Args:
            code: 待分析的代码
            language: 编程语言
        
        Returns:
            分析结果
        """
        prompt = SYSTEM_PROMPTS["analyze"].format(
            language=language,
            code=code
        )
        return self.client.chat(prompt)
    
    def explain(self, code: str, language: str = "python") -> str:
        """
        解释代码执行流程
        
        Args:
            code: 待解释的代码
            language: 编程语言
        
        Returns:
            解释结果
        """
        prompt = SYSTEM_PROMPTS["explain"].format(
            language=language,
            code=code
        )
        return self.client.chat(prompt)
    
    def style_check(self, code: str, language: str = "python") -> str:
        """
        代码风格检查
        
        Args:
            code: 待检查的代码
            language: 编程语言
        
        Returns:
            风格检查结果
        """
        prompt = SYSTEM_PROMPTS["style_check"].format(
            language=language,
            code=code
        )
        return self.client.chat(prompt)
