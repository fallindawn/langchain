#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
环境验证脚本 - 检查所有依赖是否正确安装
"""
import sys
import importlib
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def check_import(package_name, display_name=None):
    """检查包是否可以导入"""
    if display_name is None:
        display_name = package_name
    try:
        importlib.import_module(package_name)
        print(f"[OK] {display_name} 安装成功")
        return True
    except ImportError:
        print(f"[FAIL] {display_name} 未安装")
        return False

def main():
    print("=" * 60)
    print("RAG知识库智能体 - 环境验证")
    print("=" * 60)
    print()
    
    print(f"Python 版本: {sys.version}")
    print()
    
    print("检查核心依赖:")
    print("-" * 40)
    
    checks = [
        ("langchain", "LangChain"),
        ("langchain_openai", "LangChain OpenAI"),
        ("langchain_community", "LangChain Community"),
        ("langchain_text_splitters", "LangChain Text Splitters"),
        ("fastapi", "FastAPI"),
        ("uvicorn", "Uvicorn"),
        ("pydantic", "Pydantic"),
        ("chromadb", "ChromaDB"),
        ("sentence_transformers", "Sentence-Transformers"),
        ("pypdf", "PyPDF"),
        ("docx", "python-docx"),
        ("openpyxl", "openpyxl"),
        ("bs4", "BeautifulSoup4"),
        ("fitz", "PyMuPDF"),
        ("redis", "Redis"),
        ("dotenv", "python-dotenv"),
    ]
    
    all_passed = True
    for pkg, name in checks:
        if not check_import(pkg, name):
            all_passed = False
    
    print()
    print("=" * 60)
    if all_passed:
        print("[SUCCESS] 环境验证通过！所有核心依赖已安装。")
    else:
        print("[FAILED] 环境验证失败，请安装缺失的依赖。")
    print("=" * 60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
