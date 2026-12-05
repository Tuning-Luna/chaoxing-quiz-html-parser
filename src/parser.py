import re

from bs4 import BeautifulSoup, Tag


def parse_questions(html: str) -> list[dict]:
    """
    解析 HTML 题库，提取分类、题目、选项和正确答案。

    参数:
        html: HTML 字符串

    返回:
        list[dict]: 结构化题库数据
    """
    soup = BeautifulSoup(html, "html.parser")

    result = []

    # 遍历所有题目分类
    for h2 in soup.select("h2.type_tit"):
        category = {"title": re.sub(r"\s+", " ", h2.get_text()).strip(), "questions": []}

        # 找到当前分类下的题目
        for sibling in h2.next_siblings:
            if not isinstance(sibling, Tag):
                continue

            # 遇到下一个分类，停止遍历
            if sibling.select_one(":scope") and sibling.name == "h2" and sibling.select_one(".type_tit"):
                break

            # 只处理题目容器
            if sibling.name != "div" or "questionLi" not in (sibling.get("class") or []):
                continue

            # 提取题目标题
            h3 = sibling.select_one("h3.mark_name")

            if not h3:
                continue

            # 题号
            number = h3.get_text(strip=False).strip().split(maxsplit=1)[0]

            # 题型
            question_type = h3.select_one(".colorShallow")
            question_type = question_type.get_text(strip=True) if question_type else ""

            # 题目正文
            content = h3.select_one(".qtContent")
            content = content.get_text(strip=True) if content else ""

            title = f"{number} {question_type}{content}"

            # 提取选项
            options = [li.get_text(" ", strip=True) for li in sibling.select("ul.qtDetail > li")]

            # 提取正确答案
            answer_tag = sibling.select_one(".rightAnswerContent")
            answer = answer_tag.get_text(strip=True) if answer_tag else ""

            category["questions"].append({"title": title, "options": options, "answer": answer})

        # 只保留有题目的分类
        if category["questions"]:
            result.append(category)

    return result
