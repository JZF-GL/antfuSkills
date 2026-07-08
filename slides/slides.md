---
theme: default
title: antfu/skills 技术分享
info: |
  Anthony Fu 的 Agent Skills 集合
  帮助开发者更高效地使用现代前端工具链
class: text-center
highlighter: shiki
drawings:
  persist: false
transition: slide-left
mdc: true
---

# antfu/skills

Agent Skills 集合 - 为 AI 代理提供结构化知识库

<div class="pt-12">
  <span @click="$slidev.nav.next" class="px-2 py-1 rounded cursor-pointer" hover="bg-white bg-opacity-10">
    按空格键进入下一页 <carbon:arrow-right class="inline"/>
  </span>
</div>

<div class="abs-br m-6 flex gap-2">
  <a href="https://github.com/antfu/skills" target="_blank" alt="GitHub" title="Open in GitHub"
    class="text-xl slidev-icon-btn opacity-50 !border-none !hover:text-white">
    <carbon-logo-github />
  </a>
</div>

<!--
欢迎来到 antfu/skills 技术分享。这是一个由 Anthony Fu 策划的 Agent Skills 集合。
-->

---
transition: fade-out
---

# 什么是 Agent Skill？

专门为 AI 代理设计的结构化知识文档

<div class="grid grid-cols-2 gap-4 mt-8">
<div>

### 包含内容
- 项目概述和使用场景
- 代码示例和最佳实践
- 参考文档链接

</div>
<div>

### 核心价值
- **按需加载**：只加载当前任务需要的知识
- **可分享**：团队可以共享同一套 skills
- **可维护**：与官方文档保持同步

</div>
</div>

<!--
Agent Skill 是专门为 AI 代理设计的结构化知识文档，包含项目概述、代码示例和最佳实践。
-->

---
transition: slide-up
---

# 为什么需要 Skills？

<div class="grid grid-cols-2 gap-8">
<div>

### 传统方式 ❌

- 每次都要向 AI 描述项目技术栈
- AGENTS.md 加载所有内容
- 可能超出上下文窗口限制

</div>
<div>

### Skills 方式 ✅

- **按需加载**：只加载相关知识
- **可分享**：团队共享最佳实践
- **可同步**：与官方文档保持同步

</div>
</div>

<!--
传统方式需要每次描述项目技术栈，而 Skills 方式可以按需加载，避免上下文窗口限制。
-->

---
transition: slide-left
---

# Skills vs AGENTS.md vs llms.txt

<div class="mt-8">

| 特性 | Skills | AGENTS.md | llms.txt |
|------|--------|-----------|----------|
| **加载方式** | 按需 | 全量 | 全量 |
| **可分享性** | 高 | 低 | 中 |
| **维护成本** | 中 | 低 | 低 |
| **适用场景** | 大型项目 | 小型项目 | 简单项目 |

</div>

<!--
Skills 的优势在于按需加载和高可分享性，适合大型项目和团队协作。
-->

---
transition: slide-up
---

# 项目结构

<div class="grid grid-cols-2 gap-4">
<div>

```
antfu/skills/
├── meta.ts          # 项目元数据
├── instructions/    # 生成指令
├── sources/         # 从文档生成
├── vendor/          # 外部同步
└── skills/          # 输出目录
    ├── antfu/       # 手工维护
    ├── vue/         # 从文档生成
    ├── slidev/      # 外部同步
    └── ...
```

</div>
<div>

### 三种来源
1. **手工维护**：Anthony Fu 的偏好
2. **从文档生成**：官方文档同步
3. **外部同步**：已维护的 skills

</div>
</div>

<!--
项目结构清晰，包含三种类型的 skills 来源。
-->

---
transition: fade
---

# Skills 的三种类型

<div class="grid grid-cols-3 gap-4 mt-8">
<div class="border rounded-lg p-4">

### 1. 手工维护
Anthony Fu 手工编写

**示例：**
- `antfu` - 项目规范
- `antfu-design` - 设计原则

</div>
<div class="border rounded-lg p-4">

### 2. 从文档生成
从官方文档自动生成

**示例：**
- `vue` - Vue.js 核心
- `nuxt` - Nuxt 框架
- `vite` - Vite 构建工具

</div>
<div class="border rounded-lg p-4">

### 3. 外部同步
从外部仓库同步

**示例：**
- `slidev` - 演示文稿
- `vueuse` - 组合式函数
- `turborepo` - Monorepo

</div>
</div>

<!--
三种类型的 skills 分别来自手工维护、文档生成和外部同步。
-->

---
transition: slide-left
---

# 覆盖的技术栈

<div class="grid grid-cols-2 gap-8">
<div>

### 前端框架
- **vue** - Vue.js 核心
- **nuxt** - Nuxt 框架
- **pinia** - 状态管理

### 构建工具
- **vite** - Vite 构建工具
- **vitest** - 测试框架
- **unocss** - 原子化 CSS

</div>
<div>

### 工具链
- **pnpm** - 包管理器
- **vitepress** - 静态站点
- **slidev** - 演示文稿

### 最佳实践
- **vue-best-practices** - Vue 3 规范
- **vue-router-best-practices** - 路由规范
- **web-design-guidelines** - 设计规范

</div>
</div>

<!--
覆盖了 Vue/Vite/Nuxt 生态系统的主要技术栈。
-->

---
transition: slide-up
---

# 安装使用

<div class="grid grid-cols-2 gap-8">
<div>

### 安装命令

```bash
# 安装所有 skills
pnpx skills add antfu/skills --skill='*'

# 全局安装
pnpx skills add antfu/skills --skill='*' -g

# 安装特定 skill
pnpx skills add antfu/skills --skill='vue'
```

</div>
<div>

### 使用方式

Skills 会被自动检测和加载，当你的任务涉及相关技术时，AI 代理会自动加载对应的 skills。

**支持的工具：**
- Claude Code
- Cursor
- GitHub Copilot
- 其他 AI 编程工具

</div>
</div>

<!--
安装简单，使用方便，AI 工具会自动加载相关的 skills。
-->

---
transition: fade-out
---

# Skill 文件格式

<div class="grid grid-cols-2 gap-4">
<div>

### SKILL.md（索引文件）

```yaml
---
name: skill-name
description: 简短描述
metadata:
  author: 作者
  version: "2026.1.1"
---

# 项目名称

## Core References
| Topic | Reference |
|-------|-----------|
| 主题1 | [链接](references/文件.md) |
```

</div>
<div>

### references/*.md（技能文件）

```yaml
---
name: skill-name
description: 简短描述
---

# 技能名称

## Usage
代码示例和使用模式

## Key Points
- 要点1
- 要点2
```

</div>
</div>

<!--
文件格式标准化，包含索引文件和具体的技能文件。
-->

---
transition: slide-left
---

# 实际示例：Vue Skill

<div class="grid grid-cols-2 gap-4">
<div>

```vue
<script setup lang="ts">
import { ref, computed, watch } from 'vue'

const props = defineProps<{
  title: string
  count?: number
}>()

const emit = defineEmits<{
  update: [value: string]
}>()

const model = defineModel<string>()

const doubled = computed(
  () => (props.count ?? 0) * 2
)

watch(() => props.title, (newVal) => {
  console.log('Title changed:', newVal)
})
</script>
```

</div>
<div>

### 包含内容
- Composition API 最佳实践
- Script Setup 宏
- 响应式系统
- 内置组件

### 特点
- 为 AI 代理优化
- 包含代码示例
- 与官方文档同步

</div>
</div>

<!--
Vue skill 包含了 Vue 3 的最佳实践和代码示例。
-->

---
transition: slide-up
---

# 实际示例：ESLint 配置

<div class="grid grid-cols-2 gap-4">
<div>

```js
// eslint.config.mjs
import antfu from '@antfu/eslint-config'

export default antfu({
  // 项目类型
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

</div>
<div>

### 特点
- **零配置**：开箱即用
- **框架支持**：Vue/React/Svelte/Astro
- **格式化**：ESLint + Prettier 合并
- **类型感知**：支持 TypeScript 类型检查

### 使用建议
```bash
# 运行 lint
pnpm run lint --fix
```

</div>
</div>

<!--
antfu eslint-config 是一个零配置的 ESLint 配置，支持多种框架。
-->

---
transition: fade
---

# 如何创建自己的 Skills

<div class="mt-8">

### 步骤

1. **Fork 或克隆仓库**
   ```bash
   git clone https://github.com/antfu/skills.git
   ```

2. **配置 meta.ts**
   ```ts
   export const submodules = {
     'your-project': 'https://github.com/your-org/your-repo',
   }
   ```

3. **初始化并生成**
   ```bash
   pnpm install
   pnpm start init -y
   ```

4. **让 AI 生成 skills**
   ```
   Generate skills for <project>
   ```

</div>

<!--
创建自己的 skills 只需要几个步骤，非常简单。
-->

---
transition: slide-left
---

# 最佳实践

<div class="grid grid-cols-2 gap-8 mt-8">
<div>

### 编写原则

1. **为代理重写**
   不要直接复制文档

2. **实用为主**
   关注使用模式和代码示例

3. **简洁明了**
   删除冗余，保留核心信息

</div>
<div>

### 文件组织

4. **一个概念一个文件**
   将大主题拆分为单独文件

5. **包含代码**
   始终提供可工作的代码示例

6. **解释原因**
   不只是如何使用，还要说明何时和为什么

</div>
</div>

<!--
编写 skills 需要遵循一些最佳实践，确保内容对 AI 代理有用。
-->

---
transition: slide-up
---

# 在团队中推广

<div class="grid grid-cols-3 gap-4 mt-8">
<div class="border rounded-lg p-4">

### 1. 统一团队规范

将团队的最佳实践整理成 skills，确保 everyone 遵循相同的编码规范。

**包含：**
- 代码风格
- 项目结构
- 命名规范

</div>
<div class="border rounded-lg p-4">

### 2. 项目特定 Skills

为你的项目创建专门的 skills。

**包含：**
- 项目架构说明
- 常用命令
- 部署流程

</div>
<div class="border rounded-lg p-4">

### 3. 持续更新

当项目文档更新时，同步更新对应的 skills。

**好处：**
- 保持知识库最新
- 减少维护成本
- 提高团队效率

</div>
</div>

<!--
在团队中推广 skills 可以统一规范，提高开发效率。
-->

---
transition: fade-out
---

# 总结

<div class="grid grid-cols-2 gap-8 mt-8">
<div>

### 核心价值

1. **提高效率**
   AI 代理可以快速获取相关知识

2. **统一规范**
   团队共享同一套最佳实践

3. **保持同步**
   与官方文档保持同步

4. **按需加载**
   避免上下文窗口限制

</div>
<div>

### 下一步行动

1. 尝试安装和使用 antfu/skills
2. 探索现有的 skills 内容
3. 为你的项目创建自定义 skills
4. 在团队中分享你的 skills

**参考资源：**
- GitHub: https://github.com/antfu/skills
- Agent Skills: https://agentskills.io/home

</div>
</div>

<!--
antfu/skills 是一个创新的项目，值得大家尝试和推广。
-->

---
layout: center
class: text-center
---

# 谢谢！

欢迎提问和讨论

<div class="pt-12">
  <span @click="$slidev.nav.next" class="px-2 py-1 rounded cursor-pointer" hover="bg-white bg-opacity-10">
    按空格键结束 <carbon:arrow-right class="inline"/>
  </span>
</div>

<div class="abs-br m-6 flex gap-2">
  <a href="https://github.com/antfu/skills" target="_blank" alt="GitHub" title="Open in GitHub"
    class="text-xl slidev-icon-btn opacity-50 !border-none !hover:text-white">
    <carbon-logo-github />
  </a>
</div>

<!--
感谢大家的聆听，欢迎提问和讨论。
-->