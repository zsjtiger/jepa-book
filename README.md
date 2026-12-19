# JEPA：在表征空间中预测世界（Quarto Book）

作者：**Tiger（许奎）**

基于全书 18 个 Markdown 源文档构建的 **Quarto Book** 工程，包含 48 幅可编辑矢量示意图（SVG）与高清预览图（PNG），支持 **GitHub Pages** 自动部署 HTML 在线电子书及本地一键构建 PDF。

- **在线阅读（GitHub Pages）**：`https://zsjtiger.github.io/jepa-book/`
- **GitHub 仓库**：`https://github.com/zsjtiger/jepa-book`

## GitHub Pages 发布说明

仓库已内置 [publish.yml](.github/workflows/publish.yml) 工作流：
1. 在 GitHub 仓库页面打开 **Settings → Pages**。
2. 将 **Build and deployment → Source** 设为 **GitHub Actions**。
3. 每次推送到 `main` 分支，GitHub Actions 会自动通过 Quarto 渲染 HTML 并部署至 GitHub Pages。

## 本地常用命令

```bash
# 重新生成第 0 / 2–13 章全部 43 幅 SVG 与 PNG 图表
make figures

# 重新从 source_md/ 转换并嵌入图表至 chapters/
make convert

# 仅构建 HTML 书籍站点
make html

# 仅构建 PDF 电子书（XeLaTeX + ctexbook）
make pdf

# 同时构建完整 HTML + PDF 至 _book/
make all
```
