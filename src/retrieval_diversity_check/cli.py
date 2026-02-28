import sys
import json
import argparse
from typing import Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from .core import check_diversity
from .utils import load_input

console = Console()


def main():
    parser = argparse.ArgumentParser(description='检测检索结果的多样性')
    parser.add_argument('-i', '--input', type=str, help='输入文件路径(默认: stdin)')
    parser.add_argument('-f', '--format', choices=['text', 'json'], default='text', help='输入格式(默认: text)')
    parser.add_argument('-t', '--threshold', type=float, default=0.9, help='相似度阈值(默认: 0.9)')
    parser.add_argument('-v', '--verbose', action='store_true', help='显示详细相似度矩阵')
    parser.add_argument('-o', '--output', type=str, help='保存结果到文件')

    args = parser.parse_args()

    try:
        # 加载输入
        texts = load_input(args.input, args.format)

        if len(texts) == 0:
            console.print("[yellow]警告: 未找到有效文本[/yellow]")
            return 0

        if len(texts) < 2:
            console.print("[yellow]至少需要 2 个文本进行比较[/yellow]")
            return 0

        # 检查多样性
        result = check_diversity(texts, args.threshold)

        # 输出结果
        console.print(Panel("检索多样性检查结果", style="bold blue"))
        console.print()
        console.print(f"总文本数: {result['total_texts']}")
        console.print(f"唯一文本: {result['total_texts'] - result['duplicate_count']}")
        console.print(f"重复文本: {result['duplicate_count']}")
        console.print()

        if result['duplicate_count'] > 0:
            console.print(f"[yellow]⚠️  检测到 {result['duplicate_count']} 个重复源[/yellow]")
            console.print(f"[green]💰 已为您节省 {result['token_savings']:.0f}% Token[/green]")
            console.print()
            console.print("重复文本对:")
            for i, j, sim in result['duplicates']:
                console.print(f"  • 文本 #{i+1} ↔ 文本 #{j+1} (相似度: {sim:.2f})")
        else:
            console.print("[green]✅ 未检测到重复内容[/green]")
            console.print("信息熵: 高")
            console.print(f"所有 {result['total_texts']} 个文本都具有足够的多样性")

        # 详细模式
        if args.verbose and result['total_texts'] <= 20:
            console.print()
            table = Table(title="相似度矩阵")
            table.add_column("", style="cyan")
            for i in range(result['total_texts']):
                table.add_column(f"#{i+1}", justify="center")

            for i in range(result['total_texts']):
                row = [f"#{i+1}"]
                for j in range(result['total_texts']):
                    sim = result['similarity_matrix'][i][j]
                    if i == j:
                        row.append("-")
                    elif sim > args.threshold:
                        row.append(f"[red]{sim:.2f}[/red]")
                    else:
                        row.append(f"{sim:.2f}")
                table.add_row(*row)

            console.print(table)

        return 0

    except FileNotFoundError:
        console.print("[red]错误: 输入文件未找到[/red]")
        return 1
    except json.JSONDecodeError:
        console.print("[red]错误: 无效的 JSON 格式[/red]")
        return 1
    except ValueError as e:
        console.print(f"[red]错误: {str(e)}[/red]")
        return 1
    except Exception as e:
        console.print(f"[red]错误: {str(e)}[/red]")
        return 1


if __name__ == '__main__':
    sys.exit(main())
