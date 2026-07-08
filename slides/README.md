# antfu/skills 技术分享 PPT

这是一个使用 Slidev 制作的 antfu/skills 技术分享演示文稿。

## 运行方式

### 安装依赖

```bash
pnpm install
```

### 启动开发服务器

```bash
pnpm dev
```

访问 http://localhost:3030 查看演示文稿。

### 构建静态文件

```bash
pnpm build
```

构建后的文件将输出到 `dist` 目录。

### 导出为 PDF

```bash
pnpm export
```

需要安装 `playwright-chromium`：

```bash
pnpm add -D playwright-chromium
```

## 幻灯片内容

1. **封面** - antfu/skills 介绍
2. **什么是 Agent Skill** - 核心概念
3. **为什么需要 Skills** - 传统方式 vs Skills 方式
4. **对比分析** - Skills vs AGENTS.md vs llms.txt
5. **项目结构** - 目录组织
6. **三种类型** - 手工维护、文档生成、外部同步
7. **技术栈覆盖** - 支持的工具和框架
8. **安装使用** - 如何安装和使用
9. **文件格式** - SKILL.md 和 references/*.md
10. **实际示例** - Vue Skill 和 ESLint 配置
11. **创建自己的 Skills** - 步骤指南
12. **最佳实践** - 编写原则
13. **团队推广** - 如何在团队中推广
14. **总结** - 核心价值和下一步行动
15. **结束页** - 感谢和问答

## 自定义

### 修改内容

编辑 `slides.md` 文件即可修改幻灯片内容。

### 修改主题

在 `slides.md` 的 frontmatter 中修改 `theme` 字段：

```yaml
---
theme: default  # 可选：default, seriph, apple-basic 等
---
```

### 添加动画

使用 Slidev 的动画语法：

```markdown
---
transition: slide-left
---

# 标题

内容
```

## 相关资源

- [Slidev 文档](https://sli.dev)
- [antfu/skills](https://github.com/antfu/skills)
- [Agent Skills 规范](https://agentskills.io/home)