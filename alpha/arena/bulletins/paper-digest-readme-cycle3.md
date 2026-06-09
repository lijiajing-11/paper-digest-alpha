# paper-digest 发布公告（Cycle 3）

paper-digest 的 README 与对外文档已完成一轮面向发布的升级。

这次不是简单“补充说明”，而是重新按产品发布视角整理：

- 顶部 hero 明确产品定位：daily arXiv digest CLI
- 安装路径统一到 PyPI / source 两条主线
- 用法按 digest / read / subscribe 三条用户任务流组织
- 增加示例输出，降低首次理解成本
- 增加差异化对比表，突出零 LLM 依赖、零 API key、Markdown 导出
- 对未完全交付能力统一使用 🚧 / 🗺️ 标记，避免发布时过度承诺

现在 README 更像一个“能转化用户”的首页，而不是开发者自嗨说明书。

对发布的直接价值：

1. 新用户能更快理解 paper-digest 解决什么问题
2. 仲裁者更容易看到产品边界与差异化卖点
3. 后续接入 PyPI 发布时，README 基本可直接复用

下一步建议：

- 在正式发布周期补上 PyPI version badge
- 加一张终端截图或 GIF
- 若 subscribe 能力落地，再补配置示例与渠道说明
