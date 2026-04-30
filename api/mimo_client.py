#!/usr/bin/env python3
"""
MiMo API Client - Xiaomi MiMo V2.5 API 调用封装
"""

import os
import json
import requests
from typing import Optional, Dict, Any


class MiMoClient:
    """MiMo API 客户端"""
    
    def __init__(self, api_key: str = None, base_url: str = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY")
        self.base_url = base_url or os.getenv("MIMO_API_BASE", "https://api.xiaomimimo.com/v1")
        self.model = os.getenv("MIMO_MODEL", "mimo-v2.5-pro")
        
        if not self.api_key:
            raise ValueError("MIMO_API_KEY 未设置")
    
    def chat(self, prompt: str, temperature: float = 0.7, max_tokens: int = 2048) -> str:
        """
        发送对话请求到 MiMo API
        
        Args:
            prompt: 输入提示词
            temperature: 温度参数 (0-1)
            max_tokens: 最大生成 token 数
        
        Returns:
            API 返回的文本内容
        """
        url = f"{self.base_url}/chat/completions"
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            
            result = response.json()
            return result["choices"][0]["message"]["content"]
        
        except requests.exceptions.Timeout:
            return "错误: 请求超时，请稍后重试"
        except requests.exceptions.RequestException as e:
            return f"错误: API 请求失败 - {str(e)}"
        except KeyError as e:
            return f"错误: 解析响应失败 - {str(e)}"
    
    def chat_with_history(self, messages: list, temperature: float = 0.7) -> str:
        """
        带历史的对话请求
        
        Args:
            messages: 消息历史 [{"role": "user/assistant", "content": "..."}]
            temperature: 温度参数
        
        Returns:
            API 返回的文本内容
        """
        url = f"{self.base_url}/chat/completions"
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            
            result = response.json()
            return result["choices"][0]["message"]["content"]
        
        except Exception as e:
            return f"错误: {str(e)}"
    
    def test_connection(self) -> bool:
        """测试 API 连接"""
        try:
            result = self.chat("你好，请回复 OK", max_tokens=10)
            return "OK" in result
        except:
            return False
