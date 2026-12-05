# 和io相关的函数
import json
from pathlib import Path
from typing import Any


def list_html_files(base_dir: str = ".") -> list[str]:
    """
    读取当前目录下 input/ 文件夹中的所有 *.html 文件。

    参数:
        base_dir: 基础目录，默认为当前目录 "."

    返回:
        list[str]: 相对于 base_dir 的文件路径列表，例如 ['input/a.html', 'input/b.html']
    """
    input_dir = Path(base_dir) / "input"

    if not input_dir.is_dir():
        return []

    return sorted(str(p.relative_to(base_dir)) for p in input_dir.glob("*.html") if p.is_file())


def read_html(rel_path: str | Path, base_dir: str | None = None) -> str:
    """
    读取指定的 html 文件，返回文件内容字符串。

    参数:
        rel_path: 相对于 base_dir 的文件路径（如 'input/a.html'）
        base_dir: 基准目录，默认为当前工作目录（与 list_html_files 保持一致）

    返回:
        str: 文件内容
    """
    base = Path(base_dir) if base_dir is not None else Path.cwd()
    file_path = base / rel_path

    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def write_html(content: str, filename: str, base_dir: str | None = None, encoding: str = "utf-8") -> str:
    """
    将字符串内容写入 output/ 目录下指定的 html 文件。

    参数:
        content: 要写入的字符串内容
        filename: 文件名（如 'a.html'），不支持带路径，统一写到 output/ 下
        base_dir: 基准目录，默认为当前工作目录（与 list_html_files / read_html 保持一致）
        encoding: 文件编码，默认 utf-8

    返回:
        str: 相对于 base_dir 的写入路径，例如 'output/a.html'，方便后续直接再读回来
    """
    base = Path(base_dir) if base_dir is not None else Path.cwd()
    output_dir = base / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / filename
    file_path.write_text(content, encoding=encoding)

    return str(file_path.relative_to(base))


def write_json(
    data: Any,
    filename: str,
    base_dir: str | None = None,
    encoding: str = "utf-8",
    indent: int | None = 2,
    ensure_ascii: bool = False,
) -> str:
    """
    将 Python 对象序列化为 JSON 并写入 output/ 目录下指定的文件。

    参数:
        data: 要写入的 Python 对象（dict / list / str / int 等可 JSON 序列化的对象）
        filename: 文件名（如 'a.json'），不支持带路径，统一写到 output/ 下
        base_dir: 基准目录，默认为当前工作目录（与 list_html_files / read_html 保持一致）
        encoding: 文件编码，默认 utf-8
        indent: 缩进空格数，默认 2（便于阅读）；传 None 则输出紧凑格式
        ensure_ascii: 是否将非 ASCII 字符转义，默认 False（保留中文可读性）

    返回:
        str: 相对于 base_dir 的写入路径，例如 'output/a.json'，方便后续直接再读回来
    """
    base = Path(base_dir) if base_dir is not None else Path.cwd()
    output_dir = base / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / filename
    with open(file_path, "w", encoding=encoding) as f:
        json.dump(data, f, ensure_ascii=ensure_ascii, indent=indent)

    return str(file_path.relative_to(base))


def write_md(
    content: str,
    filename: str,
    base_dir: str | None = None,
    encoding: str = "utf-8",
) -> str:
    """
    将字符串内容写入 output/ 目录下指定的 markdown 文件。

    参数:
        content: 要写入的字符串内容
        filename: 文件名（如 'a.md'），不支持带路径，统一写到 output/ 下
        base_dir: 基准目录，默认为当前工作目录（与 list_html_files / read_html 保持一致）
        encoding: 文件编码，默认 utf-8

    返回:
        str: 相对于 base_dir 的写入路径，例如 'output/a.md'，方便后续直接再读回来
    """
    base = Path(base_dir) if base_dir is not None else Path.cwd()
    output_dir = base / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / filename
    file_path.write_text(content, encoding=encoding)

    return str(file_path.relative_to(base))
