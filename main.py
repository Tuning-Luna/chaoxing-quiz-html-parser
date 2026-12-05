from pathlib import Path

from src.clean import clean_html
from src.io import list_html_files, read_html, write_html, write_json, write_md
from src.json2md import json_to_markdown
from src.parser import parse_questions

# config
IS_NEED_CLEAN = False
IS_NEED_CLEANED_HTML_FILE = False
IS_NEED_JSON_FILE = True
IS_NEED_MD_FILE = True


if __name__ == "__main__":
    html_paths = list_html_files()
    print(f"检测到{len(html_paths)}个html文件，正在进行解析......")

    for html_path in html_paths:
        html_content = read_html(html_path)

        if IS_NEED_CLEAN:
            html_content = clean_html(html_content)
            if IS_NEED_CLEANED_HTML_FILE:
                out_html_path = write_html(html_content, f"out_{Path(html_path).stem}.html")
                print("写入：", out_html_path)

        if IS_NEED_JSON_FILE:
            # 解析题库
            questions = parse_questions(html_content)
            out_json_path = write_json(questions, f"out_{Path(html_path).stem}.json")
            print("写入：", out_json_path)

            if IS_NEED_MD_FILE:
                questions_md = json_to_markdown(questions)
                out_md_path = write_md(questions_md, f"out_{Path(html_path).stem}.md")
                print("写入：", out_md_path)

    print("解析完毕")
