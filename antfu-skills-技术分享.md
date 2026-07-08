# antfu/skills 技术分享

## 项目简介

**antfu/skills** 是 Anthony Fu（Vue/Vite/Nuxt 核心团队成员）策划的 Agent Skills 集合，旨在为 AI 代理提供结构化的知识库，帮助开发者更高效地使用现代前端工具链。

### 为什么需要 Skills？

传统方式：
- 每次都要向 AI 描述项目技术栈和最佳实践
- AGENTS.md 会加载所有内容，可能超出上下文窗口限制

Skills 方式：
- 按需加载：只加载当前任务需要的知识
- 可分享：团队可以共享同一套 skills
- 可维护：与官方文档保持同步

## 核心概念

### 什么是 Agent Skill？

Agent Skill 是专门为 AI 代理设计的结构化知识文档，包含：
- 项目概述和使用场景
- 代码示例和最佳实践
- 参考文档链接

### Skills vs AGENTS.md vs llms.txt

| 特性 | Skills | AGENTS.md | llms.txt |
|------|--------|-----------|----------|
| 加载方式 | 按需 | 全量 | 全量 |
| 可分享性 | 高 | 低 | 中 |
| 维护成本 | 中 | 低 | 低 |
| 适用场景 | 大型项目 | 小型项目 | 简单项目 |

## 项目结构

```
antfu/skills/
├── meta.ts                    # 项目元数据（仓库和URL配置）
├── instructions/              # 生成skills的指令
├── sources/                   # 类型1：从文档生成的skills（OSS项目）
├── vendor/                    # 类型2：从外部仓库同步的skills
└── skills/                    # 输出目录（生成或同步的skills）
    ├── antfu/                 # 手工维护的skills
    ├── vue/                   # 从文档生成的skills
    ├── slidev/                # 从外部仓库同步的skills
    └── ...
```

## Skills 的三种类型

### 1. 手工维护的 Skills（Hand-maintained）

Anthony Fu 手工编写，反映他的个人偏好和最佳实践。

**示例：antfu skill**
```yaml
---
name: antfu
description: Anthony Fu's opinionated tooling and conventions for JavaScript/TypeScript projects.
---
```

包含内容：
- 代码组织规范
- TypeScript 配置
- ESLint 配置
- 测试规范
- 工具选择（pnpm, vitest 等）

### 2. 从文档生成的 Skills（Generated）

从官方文档自动生成，保持与上游同步。

**示例：vue skill**
```yaml
---
name: vue
description: Vue 3 Composition API, script setup macros, reactivity system...
metadata:
  source: Generated from https://github.com/vuejs/docs
---
```

包含内容：
- Composition API 最佳实践
- Script Setup 宏
- 响应式系统
- 内置组件

### 3. 从外部仓库同步的 Skills（Vendored）

从已维护 skills 的外部仓库同步。

**示例：slidev skill**
```yaml
---
name: slidev
description: Create and present web-based slidedecks for developers...
---
```

## 覆盖的技术栈

### 手工维护
- **antfu**: Anthony Fu 的 JavaScript/TypeScript 项目规范
- **antfu-design**: UnoCSS 设计原则

### 从文档生成
- **vue**: Vue.js 核心
- **nuxt**: Nuxt 框架
- **vite**: Vite 构建工具
- **vitest**: Vitest 测试框架
- **pinia**: Pinia 状态管理
- **unocss**: UnoCSS 原子化 CSS
- **pnpm**: pnpm 包管理器
- **vitepress**: VitePress 静态站点生成器

### 从外部同步
- **slidev**: 演示文稿工具
- **vueuse**: Vue 组合式函数
- **turborepo**: Monorepo 构建系统
- **vue-best-practices**: Vue 3 最佳实践
- **web-design-guidelines**: Web 设计规范

## 使用方式

### 安装

```bash
# 安装所有 skills
pnpx skills add antfu/skills --skill='*'

# 全局安装
pnpx skills add antfu/skills --skill='*' -g

# 安装特定 skill
pnpx skills add antfu/skills --skill='vue'
```

### 在 AI 工具中使用

Skills 会被自动检测和加载，当你的任务涉及相关技术时，AI 代理会自动加载对应的 skills。

## Skill 文件格式

### SKILL.md（索引文件）

```yaml
---
name: skill-name
description: 简短描述
metadata:
  author: 作者
  version: "2026.1.1"
  source: 来源URL
---

# 项目名称

> 项目简介

## Core References

| Topic | Description | Reference |
|-------|-------------|-----------|
| 主题1 | 描述1 | [链接](references/文件.md) |

## Features

### 功能1

| Feature | Usage | Reference |
|---------|-------|-----------|
| 功能1.1 | 用法1 | [链接](references/文件.md) |
```

### references/*.md（具体技能文件）

```yaml
---
name: skill-name
description: 简短描述
---

# 技能名称

简要描述

## Usage

代码示例和使用模式

## Key Points

- 要点1
- 要点2

<!--
Source references:
- 来源URL
-->
```

## 实际示例

### Vue Skill 示例

```vue
<script setup lang="ts">
import { ref, computed, watch, onMounted } from 'vue'

const props = defineProps<{
  title: string
  count?: number
}>()

const emit = defineEmits<{
  update: [value: string]
}>()

const model = defineModel<string>()

const doubled = computed(() => (props.count ?? 0) * 2)

watch(() => props.title, (newVal) => {
  console.log('Title changed:', newVal)
})

onMounted(() => {
  console.log('Component mounted')
})
</script>

<template>
  <div>{{ title }} - {{ doubled }}</div>
</template>
```

### ESLint 配置示例

```js
// eslint.config.mjs
import antfu from '@antfu/eslint-config'

export default antfu({
  // 项目类型：'lib' 用于库，'app'（默认）用于应用
  type: 'lib',
  
  // 框架支持
  vue: true,
  typescript: true,
  
  // 格式化选项
  stylistic: {
    indent: 2,
    quotes: 'single',
  },
})
```

## 如何创建自己的 Skills

### 步骤

1. **Fork 或克隆仓库**
   ```bash
   git clone https://github.com/antfu/skills.git
   cd skills
   ```

2. **安装依赖**
   ```bash
   pnpm install
   ```

3. **配置 meta.ts**
   ```ts
   export const submodules = {
     'your-project': 'https://github.com/your-org/your-repo',
   }
   ```

4. **初始化子模块**
   ```bash
   pnpm start init -y
   ```

5. **同步外部 skills**
   ```bash
   pnpm start sync
   ```

6. **生成 skills**
   ```
   让 AI 代理：Generate skills for <project>
   ```

### 最佳实践

1. **为代理重写** - 不要直接复制文档，要为 LLM 消费进行综合
2. **实用为主** - 关注使用模式和代码示例
3. **简洁明了** - 删除冗余，保留核心信息
4. **一个概念一个文件** - 将大主题拆分为单独的技能文件
5. **包含代码** - 始终提供可工作的代码示例
6. **解释原因** - 不只是如何使用，还要说明何时和为什么使用

## 在团队中推广

### 1. 统一团队规范

将团队的最佳实践整理成 skills，确保 everyone 遵循相同的编码规范。

### 2. 项目特定 skills

为你的项目创建专门的 skills，包含：
- 项目架构说明
- 常用命令
- 部署流程
- 常见问题解决方案

### 3. 持续更新

当项目文档更新时，同步更新对应的 skills。

## 总结

**antfu/skills** 是一个创新的项目，它将开发者的最佳实践和工具文档转化为 AI 代理可消费的结构化知识库。通过使用 skills，我们可以：

1. **提高效率** - AI 代理可以快速获取相关知识
2. **统一规范** - 团队共享同一套最佳实践
3. **保持同步** - 与官方文档保持同步
4. **按需加载** - 避免上下文窗口限制

### 下一步行动

1. 尝试安装和使用 antfu/skills
2. 探索现有的 skills 内容
3. 为你的项目创建自定义 skills
4. 在团队中分享你的 skills

## 参考资源

- **GitHub 仓库**: https://github.com/antfu/skills
- **Agent Skills 规范**: https://agentskills.io/home
- **Skills CLI**: https://github.com/vercel-labs/skills
- **Anthony Fu 博客**: https://antfu.me

---

*文档整理时间：2026年7月5日*
*基于 antfu/skills 仓库最新版本*