#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Miaoyuan CLI - 安装配置"""

from setuptools import setup

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="miaoyuan",
    version="2.0.0",
    description="青蓝色主题 Python 交互式命令行助手",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="MiaoYuan",
    url="https://github.com/yourusername/miaoyuan",
    py_modules=["miaoyuan"],
    python_requires=">=3.7",
    install_requires=[
        "rich>=12.0.0",
    ],
    entry_points={
        "console_scripts": [
            "miaoyuan=miaoyuan:main",
            "miao=miaoyuan:main",
            "my=miaoyuan:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Utilities",
        "Topic :: Terminals",
    ],
    keywords="cli, terminal, interactive, rich, miaoyuan",
)
