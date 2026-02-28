import json
import sys
from typing import List, Optional


def load_input(input_path: Optional[str], format: str = 'text') -> List[str]:
    """加载输入数据

    Args:
        input_path: 输入文件路径,None表示从stdin读取
        format: 输入格式 ('text' 或 'json')

    Returns:
        文本列表
    """
    if input_path is None:
        content = sys.stdin.read()
    else:
        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()

    if format == 'json':
        texts = json.loads(content)
        if not isinstance(texts, list):
            raise ValueError("JSON 格式必须是数组")
    else:
        texts = [line.strip() for line in content.split('\n') if line.strip()]

    return texts
