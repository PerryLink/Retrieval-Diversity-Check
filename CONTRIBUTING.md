# Contributing to Retrieval Diversity Check

## English

### Project Status

This is currently a personal project maintained by [PerryLink](https://github.com/PerryLink). While contributions are welcome, please note that this project is primarily developed and maintained by a single developer.

### Reporting Issues

If you encounter any bugs or have feature requests, please:

1. Check existing issues to avoid duplicates
2. Create a new issue with a clear title and description
3. Include steps to reproduce (for bugs)
4. Provide your environment details (Python version, OS, etc.)

### Development Setup

To set up the development environment:

```bash
# Clone the repository
git clone https://github.com/PerryLink/retrieval-diversity-check.git
cd retrieval-diversity-check

# Install Poetry (if not already installed)
pip install poetry

# Install dependencies
poetry install

# Run tests
poetry run pytest tests/
```

### Code Standards

This project follows PEP 8 style guidelines:

- Use 4 spaces for indentation
- Maximum line length: 88 characters (Black formatter default)
- Use meaningful variable and function names
- Add docstrings for public functions and classes

Format your code before submitting:

```bash
poetry run black src/ tests/
```

### Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature-name`)
3. Make your changes following the code standards
4. Add or update tests as needed
5. Ensure all tests pass (`poetry run pytest`)
6. Format your code with Black
7. Commit your changes with clear commit messages
8. Push to your fork and submit a pull request

Please provide a clear description of your changes in the pull request.

---

## 中文

### 项目状态

这是一个由 [PerryLink](https://github.com/PerryLink) 个人维护的项目。虽然欢迎贡献，但请注意该项目主要由单个开发者开发和维护。

### 报告问题

如果您遇到任何错误或有功能请求，请：

1. 检查现有 issues 以避免重复
2. 创建新 issue，提供清晰的标题和描述
3. 包含重现步骤（针对 bug）
4. 提供您的环境详情（Python 版本、操作系统等）

### 开发环境搭建

设置开发环境：

```bash
# 克隆仓库
git clone https://github.com/PerryLink/retrieval-diversity-check.git
cd retrieval-diversity-check

# 安装 Poetry（如果尚未安装）
pip install poetry

# 安装依赖
poetry install

# 运行测试
poetry run pytest tests/
```

### 代码规范

本项目遵循 PEP 8 风格指南：

- 使用 4 个空格缩进
- 最大行长度：88 字符（Black 格式化器默认值）
- 使用有意义的变量和函数名
- 为公共函数和类添加文档字符串

提交前格式化代码：

```bash
poetry run black src/ tests/
```

### Pull Request 流程

1. Fork 本仓库
2. 创建功能分支（`git checkout -b feature/your-feature-name`）
3. 按照代码规范进行修改
4. 根据需要添加或更新测试
5. 确保所有测试通过（`poetry run pytest`）
6. 使用 Black 格式化代码
7. 使用清晰的提交信息提交更改
8. 推送到您的 fork 并提交 pull request

请在 pull request 中提供清晰的更改描述。
