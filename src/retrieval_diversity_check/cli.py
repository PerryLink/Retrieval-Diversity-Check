import sys
import json
import argparse
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from .core import check_diversity
from .utils import load_input

console = Console()


def serialize_result(result: dict) -> dict:
    """把检查结果转换为可写入 JSON 文件的结构。"""
    return {
        'threshold': float(result['threshold']),
        'cjk_ngram_range': list(result['cjk_ngram_range']),
        'total_texts': int(result['total_texts']),
        'unique_count': int(result['unique_count']),
        'duplicate_count': int(result['duplicate_count']),
        'duplicate_indices': [int(index) for index in result['duplicate_indices']],
        'total_token_estimate': int(result['total_token_estimate']),
        'kept_token_estimate': int(result['kept_token_estimate']),
        'token_savings': float(result['token_savings']),
        'duplicates': [
            {'i': int(i), 'j': int(j), 'similarity': float(sim)}
            for i, j, sim in result['duplicates']
        ],
        'similarity_matrix': [
            [float(value) for value in row] for row in result['similarity_matrix']
        ],
    }


def main():
    parser = argparse.ArgumentParser(description='检测检索结果的多样性')
    parser.add_argument('-i', '--input', type=str, help='输入文件路径(默认: stdin)')
    parser.add_argument('-f', '--format', choices=['text', 'json'], default='text', help='输入格式(默认: text)')
    parser.add_argument('-t', '--threshold', type=float, default=0.9, help='相似度阈值(默认: 0.9)')
    parser.add_argument('-v', '--verbose', action='store_true', help='显示详细相似度矩阵')
    parser.add_argument('-o', '--output', type=str, help='把结果保存为 JSON 文件')
    parser.add_argument(
        '--cjk-ngram-min', type=int, default=2,
        help='中文 char n-gram 最小长度(默认: 2)'
    )
    parser.add_argument(
        '--cjk-ngram-max', type=int, default=4,
        help='中文 char n-gram 最大长度(默认: 4)'
    )

    args = parser.parse_args()

    try:
        if args.cjk_ngram_min < 1 or args.cjk_ngram_max < args.cjk_ngram_min:
            console.print("[red]错误: 需要满足 1 <= cjk-ngram-min <= cjk-ngram-max[/red]")
            return 1

        # 加载输入
        texts = load_input(args.input, args.format)

        if len(texts) == 0:
            console.print("[yellow]警告: 未找到有效文本[/yellow]")
            return 0

        if len(texts) < 2:
            console.print("[yellow]至少需要 2 个文本进行比较[/yellow]")
            return 0

        # 检查多样性
        result = check_diversity(
            texts,
            args.threshold,
            cjk_ngram_range=(args.cjk_ngram_min, args.cjk_ngram_max),
        )

        # 输出结果
        console.print(Panel("检索多样性检查结果", style="bold blue"))
        console.print()
        console.print(f"总文本数: {result['total_texts']}")
        console.print(f"去重后保留文本: {result['unique_count']}")
        console.print(f"可删除重复文本: {result['duplicate_count']}")
        console.print(
            f"Token 估算: 总计 {result['total_token_estimate']}，"
            f"去重后 {result['kept_token_estimate']}"
        )
        console.print()

        if result['duplicate_count'] > 0:
            console.print(
                f"[yellow]⚠️  检测到 {result['duplicate_count']} 条可删除的冗余文本[/yellow]"
            )
            console.print(
                f"[green]💰 预计可节省 {result['token_savings']:.0f}% Token（基于估算）[/green]"
            )
            console.print()
            console.print("重复文本对:")
            for i, j, sim in result['duplicates']:
                console.print(f"  • 文本 #{i+1} ↔ 文本 #{j+1} (相似度: {sim:.2f})")
        else:
            console.print("[green]✅ 未检测到重复内容[/green]")
            console.print(
                f"所有 {result['total_texts']} 个文本两两相似度均未超过阈值 {args.threshold}"
            )

        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                json.dump(serialize_result(result), f, ensure_ascii=False, indent=2)
            console.print(f"[green]结果已保存至: {args.output}[/green]")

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
