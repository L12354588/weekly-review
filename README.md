# weekly-review

读你的作息日志，让 AI 写一份周复盘。

## 它做什么

读取 `作息日志.md`，把每天的入睡/起床/体重/训练/学习/备注交给 DeepSeek 分析，
输出四段：睡眠账、哪天状态差、体重与训练的关系、下周只改一件事。
结果写入 `周复盘_AI生成.md`。

## 怎么用

1. 在 `作息日志.md` 里每天填一行
2. 把 DeepSeek 的 API key 粘进 `key.txt`
3. 双击 `运行.cmd`

## 需要什么

- Python 3.10 或更高（我在 3.12 上测试过）
- 一个 DeepSeek API key（platform.deepseek.com）