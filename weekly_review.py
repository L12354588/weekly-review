# -*- coding: utf-8 -*-
"""
weekly_review.py —— 你的第一个"能跑的东西"

它做的事：读 作息日志.md → 让 DeepSeek 分析这周的睡眠和训练 → 写出 周复盘_AI生成.md

三步：
  1. platform.deepseek.com 注册 → 充值 10 元 → 创建 API key（sk- 开头）
  2. 打开同目录的 key.txt，把里面那行换成你的 key，保存
  3. 双击 运行.cmd

想改它？只改下面 PROMPT 那一段，重新跑一次，看输出变了什么。
这基本就是 AI 应用的全部结构：输入 → prompt → 模型 → 输出。
"""

import os
from openai import OpenAI

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(HERE, "作息日志.md")
OUTPUT_FILE = os.path.join(HERE, "周复盘_AI生成.md")
KEY_FILE = os.path.join(HERE, "key.txt")

PROMPT = """补充三条背景，你必须考虑：
铁律（违反任何一条，整份分析作废）：
1. 他必须睡够 8 小时。他 24:00 入睡，所以 7:30 起只有 7.5 小时，不达标。
   任何建议都不能让他的睡眠低于 8 小时；要提前起床，必须先提前入睡。
2. 日志"备注"栏是他的原话。不要推断他的感受，没写的就写"未记录"。
3. 第一步必须列出每天的「入睡→起床」时长，把算式写出来，再做判断。禁止心算。
4. 建议必须是"如果 A 就 X，如果 B 就 Y"的形式，不要给单一路径。
5. 他只有健身房有秤，休息日没有体重数据，不要建议他天天称。
6. 他手机带上床当闹钟，静音但不关机，不要说"把手机放到远处"。
7. 他室友 7:00 有闹钟。他 24:00 睡，如果 7:30 起只有 7.5 小时，不足 8 小时。
你是一个睡眠与训练习惯的分析师。下面是一个人一周的作息日志。
请用中文输出四段，每段不超过 80 字：
1. 他这周实际睡了多久（按入睡到起床估算，不要美化，休息日也要算进去）
2. 哪几天状态差，前一天晚上发生了什么
3. 体重和训练的关系（没有数据就写"数据不足"，不要编）
4. 下周只改一件事，改什么，给一个他今晚就能做的具体动作

要求：只讲事实和下一步。不要鼓励，不要总结优点，不要写"你已经很棒了"这类话。"""


def read_key():
    """从 key.txt 读第一行有效内容。"""
    if not os.path.exists(KEY_FILE):
        return None
    with open(KEY_FILE, "r", encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("sk-") and "粘贴" not in line:
                return line
            return None
    return None


def main():
    key = read_key()
    if not key:
        print("还差一步：API key 没填。")
        print(f"打开这个文件：{KEY_FILE}")
        print("把里面那行换成你自己的 key（sk- 开头），保存，再双击一次。")
        return

    if not os.path.exists(INPUT_FILE):
        print(f"找不到 {INPUT_FILE}")
        print("请把 运行.cmd、weekly_review.py、key.txt 和 作息日志.md 放在同一个文件夹里。")
        return

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        log_text = f.read()

    client = OpenAI(api_key=key, base_url="https://api.deepseek.com")

    print("正在分析，大约 10 秒……")
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": log_text},
        ],
        temperature=0.3,
    )

    answer = resp.choices[0].message.content

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("# 本周复盘（AI 生成）\n\n" + answer + "\n")

    print("-" * 50)
    print(answer)
    print("-" * 50)
    print(f"\n已写入 {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
