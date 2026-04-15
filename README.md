# 谜语小怪

一个纯前端的中文谜语卡片页面，收录 30,028 则谜语。

## 功能

- 随机展示谜语卡片，Fisher-Yates 洗牌保证一轮内不重复
- 点击色块揭晓谜底，自带模糊动画
- 上一题 / 下一题导航，支持历史回看
- Apple 风格毛玻璃卡片设计，响应式布局

## 在线访问

通过 GitHub Pages 访问：[谜语小怪](https://ytygxfmgzx.github.io/riddle_demo/)

## 项目结构

```
├── index.html                  # 主页面
├── riddles_data.js             # 谜语数据（由构建脚本生成）
├── build_data.py               # CSV → JS 转换脚本
├── content/riddles/
│   └── riddles_260415_utf8.csv # 原始谜语数据
└── uv.lock                     # uv 依赖锁文件
```

## 数据更新

若 CSV 数据有变更，重新运行构建脚本：

```bash
uv run build_data.py
```

## 本地使用

直接双击 `index.html` 即可在浏览器中打开，无需服务器。
