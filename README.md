# CodeMentor - AI-Powered Smart Code Coach

<div align="center">

![CodeMentor](https://img.shields.io/badge/CodeMentor-AI%20Code%20Coach-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![License](https://img.shields.io/badge/License-MIT-orange)

**基于 Xiaomi MiMo API 的智能编程教学助手**
*实时分析、纠错、优化，让学习编程更高效*

</div>

---

## 🌟 项目简介

CodeMentor 是一款基于 Xiaomi MiMo V2.5 大模型的智能代码教练应用。它能实时分析代码、解释错误、优化建议、生成练习题，帮助编程学习者快速提升。

### 核心功能

- ✅ **代码分析** - 上传代码片段，AI 实时分析逻辑与风格
- ✅ **错误诊断** - 自动识别 bug 并给出修复方案
- ✅ **优化建议** - 提供性能优化和代码重构建议
- ✅ **学习问答** - 编程问题随时提问，AI 详细解答
- ✅ **多语言支持** - Python / JavaScript / Java / C++ / Go 等

---

## 🚀 快速开始

### 环境要求

- Python 3.8+
- Xiaomi MiMo API Key ([申请地址](https://platform.xiaomimimo.com))

### 安装

```bash
# 克隆项目
git clone https://github.com/YOUR_USERNAME/codementor.git
cd codementor

# 安装依赖
pip install -r requirements.txt

# 配置 API Key
cp .env.example .env
# 编辑 .env 文件，填入你的 MiMo API Key
```

### 使用

```bash
# 启动命令行版本
python codementor.py

# 交互模式示例
> 分析代码: print("Hello World"
[AI 返回分析结果]
```

---

## 📁 项目结构

```
codementor/
├── codementor.py          # 主程序入口
├── api/
│   └── mimo_client.py     # MiMo API 客户端
├── core/
│   ├── analyzer.py        # 代码分析器
│   ├── corrector.py       # 错误修复器
│   └── optimizer.py        # 代码优化器
├── prompts/
│   └── system_prompts.py  # 提示词模板
├── .env.example           # 环境变量示例
├── requirements.txt       # 依赖列表
└── README.md
```

---

## 🔧 API 配置

在 [Xiaomi MiMo API 开放平台](https://platform.xiaomimimo.com) 注册后，获取 API Key 并配置：

```bash
# .env 文件
MIMO_API_KEY=your_api_key_here
MIMO_API_BASE=https://api.xiaomimimo.com/v1
```

---

## 💡 应用场景

| 场景 | 说明 |
|------|------|
| 编程教学 | AI 实时辅导学生写代码 |
| 代码评审 | 自动检查代码质量与潜在问题 |
| 自学辅助 | 随时提问，获得详细解答 |
| 面试准备 | 生成面试题并模拟回答 |

---

## 🎯 技术栈

- **AI 模型**: Xiaomi MiMo V2.5 (推理模型 + 多模态)
- **语言**: Python 3.8+
- **框架**: 支持 Claude Code / Cursor / OpenClaw 接入

---

## 📄 许可证

本项目采用 MIT 许可证。

---

## 👤 作者

- GitHub: [YOUR_GITHUB]
- Email: [YOUR_EMAIL]

---

*本项目参与 Xiaomi MiMo 100T 百万亿 Token 创造者激励计划*
