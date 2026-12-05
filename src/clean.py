# 清洗原始html文件
from bs4 import BeautifulSoup


def extract_clean_body(html: str) -> str:
    """
    清洗 HTML 字符串，只保留 body 正文部分。

    处理：
        1. 删除 style / script / link 标签
        2. 删除所有 input[type=hidden] 隐藏表单域
        3. 删除空 div（无文本、无子元素）
        4. 删除所有标签上的行内 style 属性
        5. 只保留 body 内部内容
    """
    soup = BeautifulSoup(html, "lxml")

    # 1. 删除 style / script / link 标签
    for tag in soup(["style", "script", "link"]):
        tag.decompose()

    # 2. 删除隐藏 input（type=hidden），保留可见 input
    for tag in soup.find_all("input", attrs={"type": "hidden"}):
        tag.decompose()

    # 3. 删除空 div（自底向上，避免删了子节点后父节点变空却漏删）
    for div in soup.find_all("div"):
        # 无文本（去空白）且无子元素 → 视为空
        if not div.get_text(strip=True) and not div.find(True):
            div.decompose()

    # 4. 清理所有标签上的行内 style 属性
    for tag in soup.find_all(style=True):
        del tag["style"]

    body = soup.body
    if body is None:
        return ""
    return str(body)


def extract_mark_item(html: str) -> str:
    """提取 <div class="mark_item ans-cc"> 的内部 HTML。"""
    soup = BeautifulSoup(html, "lxml")
    return "".join(div.decode_contents() for div in soup.select("div.mark_item.ans-cc"))


def remove_collect_and_answer(html: str) -> str:
    """清除收藏按钮区块和"我的答案"区块。"""
    soup = BeautifulSoup(html, "lxml")

    # 1. 收藏按钮：<a class="tit_collcet_btn">…<span class="collectText">收藏</span>…</a>
    for a in soup.select("a.tit_collcet_btn"):
        a.decompose()

    # # 2. "我的答案"区块：<span class="colorDeep marginRight40 fl">…我的答案…</span>
    # for span in soup.select("span.colorDeep"):
    #     # 仅删包含"我的答案"的，避免误删其他 colorDeep
    #     if span.find(class_="stuAnswerContent") or "我的答案" in span.get_text():
    #         span.decompose()

    body = soup.body
    return str(body) if body else str(soup)


def clean_html(html_content):
    # 清洗html
    html_content = extract_clean_body(html_content)
    html_content = extract_mark_item(html_content)
    html_content = remove_collect_and_answer(html_content)
    return html_content
