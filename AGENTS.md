# AGENTS.md

This file defines rules for AI coding agents working on this repository.

---

## 项目概述

本项目名称为 **Vault Agent**。

这是一个基于 AI 的个人知识管理系统，目标是：

- 支持文档导入（Markdown / PDF）
- 自动结构化知识（摘要、标签、概念）
- 建立知识之间的关联
- 支持基于知识库的问答（RAG）
- 构建可持续演化的个人知识体系

⚠️ 注意：  
本项目 **不是简单的聊天机器人项目**。

---

## 技术栈

### 前端
- Nuxt 4（Vue 3 + TypeScript）
- Pinia
- Tailwind CSS

### 后端
- FastAPI
- SQLAlchemy（2.0 风格）
- Alembic
- PostgreSQL

### 后续（当前阶段不实现）
- Chroma（向量数据库）
- LLM 调用（OpenAI / Claude / 本地模型）
- 知识图谱
- memory 系统

---

## 架构规范

### 后端结构

- API 层：`app/api/routes`
- 业务逻辑层：`app/services`
- 数据模型：`app/models`
- 数据结构（Schema）：`app/schemas`
- 配置：`app/core`

❗必须遵守：

- ❌ 不要把业务逻辑写在 route 里  
- ❌ 不要在多个地方重复实现相同逻辑  
- ✅ 所有核心逻辑必须放在 `services` 层  

---

### 前端结构

- 页面：`pages/`
- 组件：`components/`
- 状态管理：`stores/`
- API 调用：`composables/useApi.ts`

❗必须遵守：

- ❌ 不要在组件里直接写 API 请求逻辑  
- ❌ 不要把业务逻辑混在 UI 组件中  
- ✅ 所有接口调用必须通过 composable 封装  

---

## 编码规范

- 优先写简单、清晰、可读性高的代码  
- 函数保持单一职责  
- 命名清晰一致  
- 不要过度抽象  
- 不要提前优化  

---

## 当前开发阶段规则

当前阶段：**项目初始化（Scaffolding）**

### 允许实现：
- 文档上传  
- 文档列表  
- 基础 API  
- 基础 UI 页面  

### 暂不实现：
- 向量检索  
- embedding  
- LLM 调用  
- Agent 工作流  
- memory 系统  

---

## 文件修改规则

- ❌ 不要修改无关文件  
- ❌ 不要随意重命名文件  
- ❌ 不要引入破坏性修改  
- ✅ 修改前先理解现有结构  

---

## 代码风格

### Python
- 使用 SQLAlchemy 2.0 风格  
- 必须使用类型标注（type hints）  

### TypeScript
- 尽量使用严格类型  
- 避免使用 `any`  

---

## 决策原则

当不确定如何实现时：

- 优先选择最简单可行方案  
- 保持结构可扩展  
- 遵循现有代码风格与模式  

---

## 总体原则

> 优先保证结构清晰，其次再考虑功能复杂度。