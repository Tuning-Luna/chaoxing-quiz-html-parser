import json


def json_to_markdown(data) -> str:
    """
    将题目 JSON 转换为 Markdown 字符串。

    参数:
        data: list 或 JSON 字符串

    返回:
        str: Markdown 格式字符串
    """
    if isinstance(data, str):
        data = json.loads(data)

    lines = []

    for section in data:
        section_title = section.get("title", "").strip()
        if section_title:
            lines.append(f"# {section_title}")
            lines.append("")

        for q in section.get("questions", []):
            title = q.get("title", "").strip()
            options = q.get("options", []) or []
            answer = q.get("answer", "")

            lines.append(f"## {title}")
            lines.append("")

            for opt in options:
                lines.append(f"- {opt}")

            if options:
                lines.append("")

            lines.append(f"答案： **{answer}**")
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"
