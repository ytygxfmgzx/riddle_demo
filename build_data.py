"""将谜语 CSV 转为 JS 数据文件，供 index.html 引用。"""

import csv
import json

INPUT = "content/riddles/riddles_260415_utf8.csv"
OUTPUT = "riddles_data.js"


def main():
    with open(INPUT, encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # 跳过表头

        rows = []
        for row in reader:
            # row: [id, question, hint, answer, explain]
            question = row[1]
            hint = row[2]
            answer = row[3]
            rows.append(f"[{json.dumps(question, ensure_ascii=False)},{json.dumps(hint, ensure_ascii=False)},{json.dumps(answer, ensure_ascii=False)}]")

    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write("var RIDLLES = [\n")
        f.write(",\n".join(rows))
        f.write("\n];\n")

    print(f"已生成 {OUTPUT}，共 {len(rows)} 条谜语")


if __name__ == "__main__":
    main()
