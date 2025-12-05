# HackathonCTO - Product Design Document
# HackathonCTO - 产品设计文档

**Version / 版本**: 1.0
**Date / 日期**: 2025-01-12
**Author / 作者**: Ruoke
**Timeline / 时间线**: 10 days

---

## Table of Contents / 目录

1. [Executive Summary / 执行摘要](#executive-summary)
2. [Problem Statement / 问题陈述](#problem-statement)
3. [Solution Overview / 解决方案概述](#solution-overview)
4. [User Personas & Scenarios / 用户画像与场景](#user-personas)
5. [Product Features / 产品功能](#product-features)
6. [Technical Architecture / 技术架构](#technical-architecture)
7. [Data Strategy / 数据策略](#data-strategy)
8. [Multi-Agent System / 多智能体系统](#multi-agent-system)
9. [RAG Implementation / RAG实现](#rag-implementation)
10. [MCP Integration / MCP集成](#mcp-integration)
11. [Development Timeline / 开发时间表](#development-timeline)
12. [Success Metrics / 成功指标](#success-metrics)
13. [Competitive Analysis / 竞品分析](#competitive-analysis)

---

## 1. Executive Summary / 执行摘要 {#executive-summary}

### English
**HackathonCTO** is an AI-powered system design advisor specifically built for time-constrained hackathon participants. Unlike general-purpose AI assistants that provide "ideal" architecture solutions, HackathonCTO focuses on what can actually be built within 24-72 hours, helping teams avoid over-engineering and deliver working demos.

**Key Differentiator**: While ChatGPT gives you the "correct" system design, HackathonCTO tells you what to skip, provides time estimates based on real projects, and generates starter code to accelerate development.

### 中文
**HackathonCTO** 是专为时间受限的黑客松参赛者打造的AI系统设计顾问。与提供"理想"架构方案的通用AI助手不同，HackathonCTO专注于24-72小时内真正能做出来的东西，帮助团队避免过度设计，交付可演示的作品。

**核心差异化**：ChatGPT告诉你"正确"的系统设计，HackathonCTO告诉你什么可以跳过、基于真实项目提供时间估算、并生成启动代码加速开发。

---

## 2. Problem Statement / 问题陈述 {#problem-statement}

### English

**The Core Problem**:
Hackathon participants face a unique constraint: they need to make critical technical decisions under severe time pressure (24-72 hours) without prior experience in rapid prototyping.

**Current Pain Points**:
1. **Over-engineering**: Following "best practices" from tech blogs leads to incomplete projects
   - Example: Spending 8 hours setting up Kubernetes for a 2-container app
2. **Poor time estimation**: Not knowing what's feasible in 48 hours
   - Example: Attempting to build a recommendation ML model from scratch
3. **Analysis paralysis**: Too many technology choices, no guidance on trade-offs
   - Example: PostgreSQL vs MongoDB vs Firebase - which for a weekend project?
4. **No validation**: Uncertain if the chosen approach has been successfully executed before

**Why Existing Solutions Fall Short**:
- **ChatGPT/Claude**: Gives production-grade solutions, not hackathon-appropriate MVPs
- **System Design Resources**: Designed for interviews/production, not 48-hour sprints
- **Tech Blogs**: Showcase mature systems with months of development

### 中文

**核心问题**：
黑客松参赛者面临独特的约束：需要在严格的时间压力下（24-72小时）做出关键技术决策，但缺乏快速原型开发的经验。

**当前痛点**：
1. **过度设计**：遵循技术博客的"最佳实践"导致项目无法完成
   - 例如：花8小时为一个2容器应用配置Kubernetes
2. **时间估算不准**：不知道48小时内什么是可行的
   - 例如：尝试从零训练推荐系统的ML模型
3. **选择困难**：技术选项太多，没有权衡指导
   - 例如：PostgreSQL vs MongoDB vs Firebase - 周末项目用哪个？
4. **无法验证**：不确定选择的方案是否有人成功执行过

**现有方案的不足**：
- **ChatGPT/Claude**：给出生产级方案，而非适合黑客松的MVP
- **系统设计资源**：为面试/生产环境设计，而非48小时冲刺
- **技术博客**：展示经过数月开发的成熟系统

---

## 3. Solution Overview / 解决方案概述 {#solution-overview}

### English

**HackathonCTO = RAG on Real Hackathon Projects + Multi-Agent Critical Thinking**

**Core Value Proposition**:
> "Your AI CTO that knows what can actually be built in a weekend"

**How It Works**:
```
Input:
  - Project idea: "Real-time collaborative whiteboard"
  - Constraints: 48 hours, 3-person team, Python + React

Output:
  1. ✅ MVP Scope (must-have features only)
  2. ❌ What to skip (and why)
  3. ⏰ Hour-by-hour development plan
  4. 💰 Cost estimate (cloud services)
  5. 🔍 3 similar winning projects (proof it's feasible)
  6. 🚀 Starter code repository
```

**Key Insight**:
The system's knowledge base consists of **real hackathon winning projects** (from Devpost, GitHub, MLH), not generic tech blogs. This enables:
- Time estimates grounded in reality ("This feature took 6 hours in Project X")
- Technology choices validated by successful executions
- Scope recommendations based on what actually won

### 中文

**HackathonCTO = 真实黑客松项目的RAG + 多智能体批判性思维**

**核心价值主张**：
> "懂得周末能做出什么的AI技术顾问"

**工作原理**：
```
输入：
  - 项目想法："实时协作白板"
  - 约束条件：48小时，3人团队，Python + React

输出：
  1. ✅ MVP范围（仅必需功能）
  2. ❌ 可跳过内容（及原因）
  3. ⏰ 逐小时开发计划
  4. 💰 成本估算（云服务）
  5. 🔍 3个类似的获奖项目（证明可行）
  6. 🚀 启动代码仓库
```

**关键洞察**：
系统的知识库由**真实的黑客松获奖项目**（来自Devpost、GitHub、MLH）组成，而非通用技术博客。这使得：
- 时间估算基于现实（"该功能在项目X中耗时6小时"）
- 技术选择经过成功执行验证
- 范围推荐基于实际获奖项目

---

## 4. User Personas & Scenarios / 用户画像与场景 {#user-personas}

### Persona 1: College Hackathon Participant / 大学黑客松参赛者

**English**:
- **Name**: Alex, CS Junior
- **Experience**: 2 years coding, first hackathon
- **Pain Point**: "I don't know if we can build a real-time chat in 24 hours"
- **Goal**: Submit a working demo, learn new tech
- **Use Case**: Friday night, just got the theme, needs to plan tech stack

**Scenario**:
```
11 PM Friday: Theme announced - "Build a collaboration tool"
Alex inputs: "3-person video chat with screen sharing, 36 hours, JavaScript"
HackathonCTO responds:
  ❌ Don't build video chat from scratch (use Twilio/Agora SDK)
  ✅ Focus on unique features (shared drawing canvas)
  ⏰ Timeline: 8h integration, 16h custom features, 12h polish
  🎯 Example: "CollabCanvas" won TreeHacks 2023 with this approach
```

### 中文：
- **姓名**：Alex，大三CS学生
- **经验**：2年编程，第一次参加黑客松
- **痛点**："不知道24小时能不能做出实时聊天"
- **目标**：提交可工作的demo，学习新技术
- **使用场景**：周五晚上，刚公布主题，需要规划技术栈

**场景**：
```
周五晚11点：主题公布 - "构建协作工具"
Alex输入："3人视频聊天+屏幕共享，36小时，JavaScript"
HackathonCTO回复：
  ❌ 不要从零构建视频聊天（使用Twilio/Agora SDK）
  ✅ 专注独特功能（共享画布）
  ⏰ 时间线：8h集成，16h自定义功能，12h打磨
  🎯 案例："CollabCanvas"用这个方案赢得TreeHacks 2023
```

---

### Persona 2: Startup Founder / 创业者

**English**:
- **Name**: Sarah, Non-technical founder
- **Experience**: Business background, limited coding
- **Pain Point**: "Need a quick prototype to pitch investors next week"
- **Goal**: Build MVP fast, understand technical feasibility
- **Use Case**: Needs to brief a freelance developer

**Scenario**:
```
Sarah: "Job matching platform for remote workers, 5 days timeline"
HackathonCTO:
  Phase 1 (Day 1-2): Use Airtable as database (no backend coding)
  Phase 2 (Day 3-4): Build frontend with no-code tool (Webflow + Zapier)
  Phase 3 (Day 5): Deploy on Vercel
  💰 Total cost: ~$50/month
  🎯 Similar: "RemoteMatch" built in 72h, acquired seed funding
```

### 中文：
- **姓名**：Sarah，非技术创始人
- **经验**：商业背景，编程有限
- **痛点**："下周要给投资人展示，需要快速原型"
- **目标**：快速构建MVP，了解技术可行性
- **使用场景**：需要向自由开发者说明需求

**场景**：
```
Sarah："远程工作者求职匹配平台，5天时间线"
HackathonCTO：
  阶段1（第1-2天）：用Airtable做数据库（无需后端编程）
  阶段2（第3-4天）：用无代码工具构建前端（Webflow + Zapier）
  阶段3（第5天）：部署到Vercel
  💰 总成本：约50美元/月
  🎯 类似案例："RemoteMatch"72小时构建，获种子轮融资
```

---

### Persona 3: Experienced Developer / 有经验的开发者

**English**:
- **Name**: Jordan, Senior Engineer
- **Experience**: 5 years, doing hackathons for fun
- **Pain Point**: "I over-engineer and never finish"
- **Goal**: Complete a project for once, try new tech
- **Use Case**: Wants to experiment with new framework

**Scenario**:
```
Jordan: "Real-time multiplayer game, 48h, want to try Rust + WebAssembly"
Critic Agent:
  ⚠️ Warning: Rust has steep learning curve
  ⏰ WASM setup alone: 8-12 hours (based on 5 similar projects)
  💡 Suggestion: Use Rust for game logic only, Node.js for server
  Or: Stick to TypeScript if you want to finish

Jordan: "OK, TypeScript it is"
HackathonCTO: Generates Phaser.js + Colyseus starter template
```

### 中文：
- **姓名**：Jordan，高级工程师
- **经验**：5年，玩黑客松
- **痛点**："我总是过度设计，从未完成过"
- **目标**：这次要完成项目，尝试新技术
- **使用场景**：想实验新框架

**场景**：
```
Jordan："实时多人游戏，48小时，想试试Rust + WebAssembly"
批判智能体：
  ⚠️ 警告：Rust学习曲线陡峭
  ⏰ 仅WASM配置：8-12小时（基于5个类似项目）
  💡 建议：仅游戏逻辑用Rust，服务器用Node.js
  或：如果想完成就用TypeScript

Jordan："好吧，用TypeScript"
HackathonCTO：生成Phaser.js + Colyseus启动模板
```

---

## 5. Product Features / 产品功能 {#product-features}

### Core Features (MVP) / 核心功能（MVP）

#### 5.1 Smart Scope Definition / 智能范围定义

**English**:
```
Input: User describes desired features
Output:
  ✅ Must-Have (critical for demo)
  🔶 Nice-to-Have (if time permits)
  ❌ Skip (not worth the time)
```

**Example**:
```
User: "I want user authentication, social login, password reset, 2FA"

Output:
✅ Must-Have:
  - Email/password auth (use Firebase Auth: 2 hours)

🔶 Nice-to-Have:
  - Google OAuth (add if time remains: +1 hour)

❌ Skip:
  - Password reset (use Firebase's built-in, don't customize)
  - 2FA (overkill for hackathon, judges won't test it)

💡 Why: 3 winning projects skipped 2FA and still won
```

**中文**:
```
输入：用户描述期望功能
输出：
  ✅ 必须有（demo的关键）
  🔶 可选有（如果有时间）
  ❌ 跳过（不值得花时间）
```

**示例**:
```
用户："我想要用户认证、社交登录、密码重置、双因素认证"

输出：
✅ 必须有：
  - 邮箱/密码认证（用Firebase Auth：2小时）

🔶 可选有：
  - Google OAuth（如果有时间：+1小时）

❌ 跳过：
  - 密码重置（用Firebase内置的，不要自定义）
  - 双因素认证（对黑客松过度，评委不会测试）

💡 原因：3个获奖项目跳过了双因素认证仍然获奖
```

---

#### 5.2 Time Estimator Agent / 时间估算智能体

**English**:
Based on real project data, estimates development time for each task.

```
Task: "Build REST API for user management"

Analysis:
📊 Data from 23 similar projects:
  - Average: 4.5 hours
  - Range: 2-8 hours
  - Fast approach: Use FastAPI + SQLAlchemy (2-3h)
  - Full approach: Custom auth middleware (6-8h)

⏰ Recommended: 3 hours (FastAPI template)

📅 Schedule:
  Hour 1: Setup FastAPI boilerplate
  Hour 2: Database models + CRUD
  Hour 3: Testing + documentation
```

**中文**:
基于真实项目数据，估算每个任务的开发时间。

```
任务："构建用户管理REST API"

分析：
📊 来自23个类似项目的数据：
  - 平均：4.5小时
  - 范围：2-8小时
  - 快速方法：使用FastAPI + SQLAlchemy（2-3小时）
  - 完整方法：自定义认证中间件（6-8小时）

⏰ 推荐：3小时（FastAPI模板）

📅 进度：
  第1小时：配置FastAPI样板
  第2小时：数据库模型 + CRUD
  第3小时：测试 + 文档
```

---

#### 5.3 Critic Agent / 批判智能体

**English**:
Questions design decisions to prevent over-engineering.

```
User: "I'll use microservices architecture"

Critic: 🤔 Hold on...
  Q: How many services do you need?
  User: "3 services: auth, posts, notifications"

  Q: What's your deployment experience with Docker/K8s?
  User: "First time"

  ⚠️ Red Flag:
    - Setting up microservices: 12-16 hours
    - You have 48 hours total
    - That's 25-33% of your time on infrastructure

  💡 Recommendation:
    - Use a monolith with modular structure
    - Separate services only if ABSOLUTELY necessary
    - Example: "TaskMaster" won MLH with a monolith

  Decision: Monolith or Microservices?
```

**中文**:
质疑设计决策以防止过度设计。

```
用户："我要用微服务架构"

批判者：🤔 等等...
  问：你需要多少个服务？
  用户："3个服务：认证、帖子、通知"

  问：你有Docker/K8s部署经验吗？
  用户："第一次用"

  ⚠️ 危险信号：
    - 配置微服务：12-16小时
    - 你总共48小时
    - 这占了总时间的25-33%在基础设施上

  💡 推荐：
    - 使用模块化结构的单体应用
    - 仅在绝对必要时分离服务
    - 案例："TaskMaster"用单体应用赢得MLH

  决策：单体还是微服务？
```

---

#### 5.4 Cost Estimator Agent / 成本估算智能体

**English**:
Provides transparent cost breakdown for cloud services.

```
System: Real-time chat app
Scale: 100 concurrent users
Duration: Demo weekend + 1 month post-hackathon

💰 Cost Breakdown:

Backend (Node.js):
  - Heroku Hobby Dyno: $7/month
  - OR Railway (Free tier): $0/month ✅ Recommended

Database (PostgreSQL):
  - Railway Free tier: $0/month (500MB)
  - Supabase Free: $0/month (500MB) ✅ Easier setup

WebSocket (Real-time):
  - Included in Railway/Heroku: $0 extra

Storage (Images):
  - Cloudinary Free: $0/month (25GB)

CDN:
  - Cloudflare Free: $0/month

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total: $0/month (using free tiers)

⚠️ Note: 100 users is well within free tier limits
🔄 Scale to 10k users: ~$50/month
```

**中文**:
提供云服务的透明成本分解。

```
系统：实时聊天应用
规模：100并发用户
时长：demo周末 + 赛后1个月

💰 成本分解：

后端（Node.js）：
  - Heroku Hobby Dyno：7美元/月
  - 或 Railway（免费层）：0美元/月 ✅ 推荐

数据库（PostgreSQL）：
  - Railway免费层：0美元/月（500MB）
  - Supabase免费：0美元/月（500MB）✅ 配置更简单

WebSocket（实时）：
  - Railway/Heroku包含：无额外费用

存储（图片）：
  - Cloudinary免费：0美元/月（25GB）

CDN：
  - Cloudflare免费：0美元/月

━━━━━━━━━━━━━━━━━━━━━━━━━━
总计：0美元/月（使用免费层）

⚠️ 注意：100用户完全在免费层限额内
🔄 扩展到1万用户：约50美元/月
```

---

#### 5.5 Technology Validator / 技术验证器

**English**:
Checks if proposed tech stack has been successfully used in hackathons.

```
User: "I want to use Rust + Actix + Diesel ORM + PostgreSQL"

Validator: 🔍 Searching 847 hackathon projects...

Results:
  ✅ PostgreSQL: 234 projects (proven)
  ⚠️ Rust: 12 projects (rare)
    - Of 12, only 3 finished on time
    - Average setup time: 6.5 hours

  💡 Alternatives with higher success rate:
    - Node.js + Express: 189 projects, 92% completion
    - Python + FastAPI: 156 projects, 89% completion

  ⚡ Fast Path:
    Keep PostgreSQL, switch backend to FastAPI
    Estimated time saved: 4-6 hours
```

**中文**:
检查提议的技术栈是否在黑客松中成功使用过。

```
用户："我想用Rust + Actix + Diesel ORM + PostgreSQL"

验证器：🔍 搜索847个黑客松项目...

结果：
  ✅ PostgreSQL：234个项目（已验证）
  ⚠️ Rust：12个项目（罕见）
    - 12个中只有3个按时完成
    - 平均配置时间：6.5小时

  💡 成功率更高的替代方案：
    - Node.js + Express：189个项目，92%完成率
    - Python + FastAPI：156个项目，89%完成率

  ⚡ 快速路径：
    保留PostgreSQL，后端换成FastAPI
    预计节省时间：4-6小时
```

---

#### 5.6 Starter Code Generator / 启动代码生成器

**English**:
Generates project template based on validated patterns.

```
Input: "Real-time collaborative todo list, React + Node.js"

Output: GitHub repository with:

  /frontend
    ├── src/
    │   ├── components/TodoList.jsx
    │   ├── hooks/useWebSocket.js
    │   └── App.jsx
    ├── package.json (all deps included)
    └── README.md

  /backend
    ├── server.js (WebSocket + Express)
    ├── db/schema.sql
    └── package.json

  docker-compose.yml (one-command startup)
  .env.example
  DEPLOYMENT.md (Railway deploy guide)

✅ Features included:
  - Real-time sync (Socket.io)
  - Basic CRUD operations
  - SQLite database (easy setup)
  - Docker containerization

📝 TODO for you:
  [ ] Add authentication (guide in docs/)
  [ ] Customize UI styling
  [ ] Deploy to Railway (15 min)

⏰ Time saved: ~6 hours of boilerplate setup
```

**中文**:
基于验证过的模式生成项目模板。

```
输入："实时协作待办列表，React + Node.js"

输出：GitHub仓库包含：

  /frontend
    ├── src/
    │   ├── components/TodoList.jsx
    │   ├── hooks/useWebSocket.js
    │   └── App.jsx
    ├── package.json（所有依赖已包含）
    └── README.md

  /backend
    ├── server.js（WebSocket + Express）
    ├── db/schema.sql
    └── package.json

  docker-compose.yml（一键启动）
  .env.example
  DEPLOYMENT.md（Railway部署指南）

✅ 包含功能：
  - 实时同步（Socket.io）
  - 基本CRUD操作
  - SQLite数据库（易于配置）
  - Docker容器化

📝 你需要完成：
  [ ] 添加认证（指南在docs/）
  [ ] 自定义UI样式
  [ ] 部署到Railway（15分钟）

⏰ 节省时间：约6小时样板代码配置
```

---

### Advanced Features (If Time Permits) / 高级功能（如果有时间）

#### 5.7 Team Task Allocator / 团队任务分配器

**English**:
Suggests task division based on team size and skills.

```
Team: 3 people, 48 hours
  - Alice: React (expert), Node.js (basic)
  - Bob: Python (expert), DevOps (intermediate)
  - Carol: Design (expert), HTML/CSS (intermediate)

Recommended Allocation:

Day 1 (Parallel work):
  Alice:
    - Setup React frontend (4h)
    - Build component library (4h)

  Bob:
    - Setup FastAPI backend (3h)
    - Database schema + APIs (5h)

  Carol:
    - Design mockups (2h)
    - CSS framework setup (2h)
    - Help Alice with styling (4h)

Day 2 (Integration):
  All: Integration + debugging (8h)
  Carol: Polish UI (8h)
  Alice & Bob: Deploy (2h each)
  All: Prepare presentation (4h)
```

**中文**:
基于团队规模和技能建议任务分工。

```
团队：3人，48小时
  - Alice: React（专家），Node.js（基础）
  - Bob: Python（专家），DevOps（中级）
  - Carol: 设计（专家），HTML/CSS（中级）

推荐分配：

第1天（并行工作）：
  Alice：
    - 配置React前端（4小时）
    - 构建组件库（4小时）

  Bob：
    - 配置FastAPI后端（3小时）
    - 数据库模式 + API（5小时）

  Carol：
    - 设计原型（2小时）
    - CSS框架配置（2小时）
    - 协助Alice做样式（4小时）

第2天（集成）：
  全员：集成 + 调试（8小时）
  Carol：优化UI（8小时）
  Alice & Bob：部署（各2小时）
  全员：准备演示（4小时）
```

---

## 6. Technical Architecture / 技术架构 {#technical-architecture}

### System Architecture Diagram / 系统架构图

```
┌─────────────────────────────────────────────────────────────┐
│                        User Interface                        │
│                    (Streamlit Web App)                       │
└────────────────┬────────────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────────────────────┐
│                   LangGraph Orchestrator                     │
│                   (Multi-Agent Coordinator)                  │
└─┬───────┬─────────┬─────────┬──────────┬────────────────┬──┘
  │       │         │         │          │                │
  ▼       ▼         ▼         ▼          ▼                ▼
┌───┐   ┌───┐    ┌───┐    ┌────┐    ┌─────┐         ┌─────┐
│ R │   │ S │    │ C │    │ T  │    │ Co  │         │ C   │
│ e │   │ c │    │ r │    │ i  │    │ s   │         │ o   │
│ t │   │ o │    │ i │    │ m  │    │ t   │         │ d   │
│ r │   │ p │    │ t │    │ e  │    │     │         │ e   │
│ i │   │ e │    │ i │    │    │    │ E   │         │     │
│ e │   │   │    │ c │    │ E  │    │ s   │         │ G   │
│ v │   │ A │    │   │    │ s  │    │ t   │         │ e   │
│ a │   │ g │    │ A │    │ t  │    │ i   │         │ n   │
│ l │   │ e │    │ g │    │ i  │    │ m   │         │     │
│   │   │ n │    │ e │    │ m  │    │ a   │         │ A   │
│ A │   │ t │    │ n │    │ a  │    │ t   │         │ g   │
│ g │   │   │    │ t │    │ t  │    │ o   │         │ e   │
│ e │   │   │    │   │    │ o  │    │ r   │         │ n   │
│ n │   │   │    │   │    │ r  │    │     │         │ t   │
│ t │   │   │    │   │    │    │    │ A   │         │     │
│   │   │   │    │   │    │ A  │    │ g   │         │     │
│   │   │   │    │   │    │ g  │    │ e   │         │     │
│   │   │   │    │   │    │ e  │    │ n   │         │     │
│   │   │   │    │   │    │ n  │    │ t   │         │     │
│   │   │   │    │   │    │ t  │    │     │         │     │
└─┬─┘   └─┬─┘    └─┬─┘    └─┬──┘    └──┬──┘         └──┬──┘
  │       │        │         │          │               │
  └───────┴────────┴─────────┴──────────┴───────────────┘
                              │
                              ▼
              ┌───────────────────────────────┐
              │         RAG System            │
              │  ┌─────────────────────────┐  │
              │  │  Vector Database        │  │
              │  │  (ChromaDB/Qdrant)      │  │
              │  │  - Project embeddings   │  │
              │  │  - Tech stack vectors   │  │
              │  │  - Time estimates       │  │
              │  └─────────────────────────┘  │
              │  ┌─────────────────────────┐  │
              │  │  Hybrid Search          │  │
              │  │  - Semantic (vectors)   │  │
              │  │  - Keyword (BM25)       │  │
              │  │  - Reranking (Cohere)   │  │
              │  └─────────────────────────┘  │
              └───────────────────────────────┘
                              │
                              ▼
              ┌───────────────────────────────┐
              │      Data Sources             │
              │  - Devpost projects (JSON)    │
              │  - GitHub repos (metadata)    │
              │  - Tech blogs (curated)       │
              └───────────────────────────────┘
```

### Technology Stack / 技术栈

**English**:

```yaml
Frontend:
  Framework: Streamlit
  Reason: Fastest development for internal tools
  Alternative: Next.js (if need custom UI)

Backend:
  Framework: FastAPI
  Agent Orchestration: LangGraph
  LLM: Claude 3.5 Sonnet (via Anthropic API)

RAG System:
  Vector DB: ChromaDB (local, easy setup)
  Embeddings: OpenAI text-embedding-3-small
  Reranking: Cohere Rerank API (optional)
  Search: Hybrid (BM25 + Semantic)

Data Storage:
  Projects DB: SQLite (simple, sufficient)
  Cache: Redis (optional, for API rate limiting)

MCP Integration:
  GitHub MCP Server: Generate repositories
  Notion MCP Server: Export reports (optional)

Deployment:
  Platform: Railway / Vercel
  Containerization: Docker
  Cost: Free tier sufficient for demo

Development Tools:
  Language: Python 3.11+
  Package Manager: Poetry
  Testing: Pytest
  Linting: Ruff
```

**中文**:

```yaml
前端:
  框架: Streamlit
  原因: 内部工具开发最快
  备选: Next.js（如需自定义UI）

后端:
  框架: FastAPI
  智能体编排: LangGraph
  LLM: Claude 3.5 Sonnet（通过Anthropic API）

RAG系统:
  向量数据库: ChromaDB（本地，易于配置）
  嵌入模型: OpenAI text-embedding-3-small
  重排序: Cohere Rerank API（可选）
  搜索: 混合（BM25 + 语义）

数据存储:
  项目数据库: SQLite（简单，够用）
  缓存: Redis（可选，用于API限流）

MCP集成:
  GitHub MCP Server: 生成代码仓库
  Notion MCP Server: 导出报告（可选）

部署:
  平台: Railway / Vercel
  容器化: Docker
  成本: 免费层足够demo使用

开发工具:
  语言: Python 3.11+
  包管理器: Poetry
  测试: Pytest
  代码检查: Ruff
```

---

## 7. Data Strategy / 数据策略 {#data-strategy}

### 7.1 Data Sources / 数据来源

**English**:

| Source | Quantity | Quality | Collection Method | Priority |
|--------|----------|---------|-------------------|----------|
| **Devpost Winners** | 500-1000 | ⭐⭐⭐⭐⭐ | Web scraping | **HIGH** |
| **GitHub Topics** | 2000+ | ⭐⭐⭐ | GitHub API | MEDIUM |
| **MLH Hackathons** | 200+ | ⭐⭐⭐⭐⭐ | Manual curation | HIGH |
| **Tech Blogs** | 50 | ⭐⭐⭐⭐ | RSS/Manual | LOW |

**Recommended Approach for 10 Days**:
Focus on **quality over quantity**. Manually curate 100-200 high-quality projects rather than scraping 10,000 mediocre ones.

**中文**:

| 来源 | 数量 | 质量 | 收集方法 | 优先级 |
|------|------|------|----------|--------|
| **Devpost获奖项目** | 500-1000 | ⭐⭐⭐⭐⭐ | 网页爬虫 | **高** |
| **GitHub主题** | 2000+ | ⭐⭐⭐ | GitHub API | 中 |
| **MLH黑客松** | 200+ | ⭐⭐⭐⭐⭐ | 人工精选 | 高 |
| **技术博客** | 50 | ⭐⭐⭐⭐ | RSS/人工 | 低 |

**10天的推荐方法**:
专注于**质量而非数量**。人工精选100-200个高质量项目，而非爬取10,000个平庸项目。

---

### 7.2 Data Schema / 数据模式

**English**:

```python
# Each project document structure
{
  "id": "devpost_12345",
  "name": "CollabWhiteboard",
  "tagline": "Real-time collaborative drawing app",
  "description": "Full description...",

  "hackathon": {
    "name": "TreeHacks 2024",
    "duration_hours": 36,
    "theme": "Collaboration tools"
  },

  "team": {
    "size": 3,
    "experience_level": "intermediate"  # beginner/intermediate/advanced
  },

  "tech_stack": {
    "frontend": ["React", "Canvas API", "Tailwind CSS"],
    "backend": ["Node.js", "Express", "Socket.io"],
    "database": ["MongoDB"],
    "deployment": ["Heroku"],
    "other": ["Yjs CRDT library"]
  },

  "features": [
    {
      "name": "Real-time drawing",
      "implementation_time_hours": 8,
      "difficulty": "medium"
    },
    {
      "name": "Multi-user cursors",
      "implementation_time_hours": 3,
      "difficulty": "easy"
    }
  ],

  "development_timeline": {
    "planning": 2,
    "core_features": 20,
    "polish": 10,
    "deployment": 4
  },

  "costs": {
    "development": 0,
    "monthly_operational": 0,  # All free tier
    "notes": "Used Heroku free tier + MongoDB Atlas free"
  },

  "outcome": {
    "award": "Best Collaboration Tool",
    "ranking": 2,
    "total_projects": 150
  },

  "links": {
    "devpost": "https://devpost.com/...",
    "github": "https://github.com/...",
    "demo": "https://..."
  },

  "lessons_learned": [
    "CRDT library saved 12+ hours vs building from scratch",
    "MongoDB was overkill, could've used Firebase"
  ],

  "metadata": {
    "scraped_date": "2025-01-12",
    "verified": true,
    "code_available": true
  }
}
```

**中文**:
```python
# 每个项目文档结构
{
  "id": "devpost_12345",
  "name": "协作白板",
  "tagline": "实时协作绘图应用",
  "description": "完整描述...",

  "hackathon": {
    "name": "TreeHacks 2024",
    "duration_hours": 36,
    "theme": "协作工具"
  },

  "team": {
    "size": 3,
    "experience_level": "intermediate"  # beginner/intermediate/advanced
  },

  "tech_stack": {
    "frontend": ["React", "Canvas API", "Tailwind CSS"],
    "backend": ["Node.js", "Express", "Socket.io"],
    "database": ["MongoDB"],
    "deployment": ["Heroku"],
    "other": ["Yjs CRDT库"]
  },

  "features": [
    {
      "name": "实时绘图",
      "implementation_time_hours": 8,
      "difficulty": "medium"
    },
    {
      "name": "多用户光标",
      "implementation_time_hours": 3,
      "difficulty": "easy"
    }
  ],

  "development_timeline": {
    "planning": 2,
    "core_features": 20,
    "polish": 10,
    "deployment": 4
  },

  "costs": {
    "development": 0,
    "monthly_operational": 0,  # 全部免费层
    "notes": "使用Heroku免费层 + MongoDB Atlas免费版"
  },

  "outcome": {
    "award": "最佳协作工具",
    "ranking": 2,
    "total_projects": 150
  },

  "links": {
    "devpost": "https://devpost.com/...",
    "github": "https://github.com/...",
    "demo": "https://..."
  },

  "lessons_learned": [
    "CRDT库比从零构建节省了12+小时",
    "MongoDB太复杂了，应该用Firebase"
  ],

  "metadata": {
    "scraped_date": "2025-01-12",
    "verified": true,
    "code_available": true
  }
}
```

---

### 7.3 Data Collection Plan / 数据收集计划

**English**:

**Day 1-2: Manual Curation (Recommended for MVP)**

```
Step 1: Define Categories (2 hours)
  - Real-time apps (chat, collaboration)
  - CRUD apps (dashboards, management systems)
  - AI/ML demos (model deployment, chatbots)
  - Mobile apps
  - Browser extensions
  - Games

Step 2: Collect 20 projects per category (8 hours)
  Sources:
    - Devpost "Winners" filter
    - MLH Season Winners page
    - GitHub "hackathon" + "winner" search

  Criteria:
    ✅ Has GitHub repo with code
    ✅ Has demo video/screenshots
    ✅ Clear documentation
    ✅ Won an award or top 3
    ✅ Completed within time limit

Step 3: Extract Structured Data (6 hours)
  For each project:
    - Read README
    - Check package.json / requirements.txt for tech stack
    - Estimate time from commit history
    - Extract features from description
    - Note any mentioned challenges

Step 4: Store in JSON (2 hours)
  - Validate schema
  - Add metadata
  - Total: 120 curated projects
```

**中文**:

**第1-2天：人工精选（MVP推荐方法）**

```
步骤1：定义类别（2小时）
  - 实时应用（聊天、协作）
  - CRUD应用（仪表板、管理系统）
  - AI/ML演示（模型部署、聊天机器人）
  - 移动应用
  - 浏览器扩展
  - 游戏

步骤2：每个类别收集20个项目（8小时）
  来源：
    - Devpost "获奖者"筛选
    - MLH赛季获奖者页面
    - GitHub "hackathon" + "winner"搜索

  标准：
    ✅ 有GitHub代码仓库
    ✅ 有demo视频/截图
    ✅ 文档清晰
    ✅ 获奖或前3名
    ✅ 在时限内完成

步骤3：提取结构化数据（6小时）
  对每个项目：
    - 阅读README
    - 检查package.json / requirements.txt获取技术栈
    - 从提交历史估算时间
    - 从描述提取功能
    - 记录提及的挑战

步骤4：存储为JSON（2小时）
  - 验证模式
  - 添加元数据
  - 总计：120个精选项目
```

---

### 7.4 Automated Scraping (If Time Permits) / 自动爬取（如果有时间）

**English**:

**Only pursue if manual curation is finished and you have time left.**

Key files to implement:
- `scrapers/devpost_scraper.py`: Scrape Devpost
- `scrapers/github_scraper.py`: Use GitHub API
- `scrapers/data_cleaner.py`: Validate and clean data

**Important**:
- Respect rate limits
- Add delays between requests
- Store raw HTML/JSON before parsing (for debugging)

**中文**:

**仅在人工精选完成且有剩余时间时进行。**

需要实现的关键文件：
- `scrapers/devpost_scraper.py`: 爬取Devpost
- `scrapers/github_scraper.py`: 使用GitHub API
- `scrapers/data_cleaner.py`: 验证和清理数据

**重要**：
- 遵守速率限制
- 请求之间添加延迟
- 解析前存储原始HTML/JSON（用于调试）

---

## 8. Multi-Agent System / 多智能体系统 {#multi-agent-system}

### Agent Architecture / 智能体架构

**English**:

```python
# Agent workflow using LangGraph

class HackathonCTOSystem:
    def __init__(self):
        self.agents = {
            "retrieval": RetrievalAgent(),      # Find similar projects
            "scope": ScopeAgent(),              # Define MVP scope
            "critic": CriticAgent(),            # Question decisions
            "time_estimator": TimeEstimator(),  # Estimate hours
            "cost_estimator": CostEstimator(),  # Calculate costs
            "code_gen": CodeGenAgent()          # Generate starter code
        }

    def run(self, user_input):
        """
        LangGraph workflow:

        1. Retrieval Agent: Find 5 similar projects
        2. Scope Agent: Propose must-have/nice-to-have/skip
        3. Critic Agent: Challenge scope (is it doable?)
        4. Time Estimator: Assign hours to each task
        5. Cost Estimator: Calculate monthly costs
        6. Code Gen: Create starter template

        Agents can loop back (e.g., Critic -> Scope -> Critic)
        """
        pass
```

**中文**:

```python
# 使用LangGraph的智能体工作流

class HackathonCTOSystem:
    def __init__(self):
        self.agents = {
            "retrieval": RetrievalAgent(),      # 查找相似项目
            "scope": ScopeAgent(),              # 定义MVP范围
            "critic": CriticAgent(),            # 质疑决策
            "time_estimator": TimeEstimator(),  # 估算小时数
            "cost_estimator": CostEstimator(),  # 计算成本
            "code_gen": CodeGenAgent()          # 生成启动代码
        }

    def run(self, user_input):
        """
        LangGraph工作流：

        1. 检索智能体：找到5个相似项目
        2. 范围智能体：提出必须/可选/跳过
        3. 批判智能体：挑战范围（可行吗？）
        4. 时间估算智能体：为每个任务分配小时数
        5. 成本估算智能体：计算月度成本
        6. 代码生成智能体：创建启动模板

        智能体可以循环（例如：批判 -> 范围 -> 批判）
        """
        pass
```

---

### Agent Specifications / 智能体规格说明

#### 8.1 Retrieval Agent / 检索智能体

**English**:

```python
class RetrievalAgent:
    """
    Finds similar hackathon projects from vector database
    """

    def retrieve(self, query: str, filters: dict) -> List[Project]:
        """
        Args:
            query: User's project description
            filters: {
                "duration_hours": 48,
                "tech_stack": ["Python"],
                "difficulty": "beginner"
            }

        Returns:
            Top 5 most similar projects

        Method:
            1. Embed query using OpenAI embeddings
            2. Hybrid search (70% semantic, 30% keyword)
            3. Filter by metadata (duration, tech stack)
            4. Rerank using Cohere (optional)
            5. Return top 5 with similarity scores
        """
        pass
```

**中文**:

```python
class RetrievalAgent:
    """
    从向量数据库中查找相似的黑客松项目
    """

    def retrieve(self, query: str, filters: dict) -> List[Project]:
        """
        参数:
            query: 用户的项目描述
            filters: {
                "duration_hours": 48,
                "tech_stack": ["Python"],
                "difficulty": "beginner"
            }

        返回:
            前5个最相似的项目

        方法:
            1. 使用OpenAI嵌入模型嵌入查询
            2. 混合搜索（70%语义，30%关键词）
            3. 按元数据过滤（时长、技术栈）
            4. 使用Cohere重排序（可选）
            5. 返回前5个及相似度分数
        """
        pass
```

---

#### 8.2 Scope Agent / 范围智能体

**English**:

```python
class ScopeAgent:
    """
    Defines MVP scope based on retrieved projects
    """

    def define_scope(self, user_request: str, similar_projects: List[Project]) -> Scope:
        """
        Analyzes what features are critical vs nice-to-have

        Logic:
            - Must-Have: Features present in >80% of similar winning projects
            - Nice-to-Have: Features in 40-80% of projects
            - Skip: Features in <40% or took >20% of total time

        Returns:
            {
                "must_have": [Feature(...), ...],
                "nice_to_have": [Feature(...), ...],
                "skip": [Feature(...), ...],
                "reasoning": "..."
            }
        """
        pass
```

**中文**:

```python
class ScopeAgent:
    """
    基于检索的项目定义MVP范围
    """

    def define_scope(self, user_request: str, similar_projects: List[Project]) -> Scope:
        """
        分析哪些功能是关键的，哪些是可选的

        逻辑:
            - 必须有：>80%的相似获奖项目中存在的功能
            - 可选有：40-80%项目中的功能
            - 跳过：<40%或耗时>总时长20%的功能

        返回:
            {
                "must_have": [Feature(...), ...],
                "nice_to_have": [Feature(...), ...],
                "skip": [Feature(...), ...],
                "reasoning": "..."
            }
        """
        pass
```

---

#### 8.3 Critic Agent / 批判智能体

**English**:

```python
class CriticAgent:
    """
    Challenges proposed scope to prevent over-engineering

    This is the MOST IMPORTANT agent for differentiation
    """

    def critique(self, scope: Scope, constraints: dict) -> CritiqueResult:
        """
        Args:
            scope: Proposed must-have/nice-to-have features
            constraints: {
                "time_hours": 48,
                "team_size": 3,
                "experience": "beginner"
            }

        Critique Logic:
            1. Time feasibility check
               - Sum up estimated hours for must-haves
               - If > 70% of available time, flag as risky

            2. Technology complexity check
               - Warn if using unfamiliar tech
               - Suggest simpler alternatives

            3. Feature necessity check
               - Question: "Do judges really care about this?"
               - Challenge: "Can you demo without this?"

        Returns:
            {
                "warnings": [Warning(...), ...],
                "recommendations": [Recommendation(...), ...],
                "approved": True/False
            }
        """
        pass

    def challenge_technology(self, tech_stack: List[str], experience: str):
        """
        Example dialogue:

        User: "I'll use Kubernetes"
        Critic: "How many services are you deploying?"
        User: "Just 2 containers"
        Critic: "Docker Compose is sufficient. K8s setup alone takes 8-12 hours."
        """
        pass
```

**中文**:

```python
class CriticAgent:
    """
    挑战提议的范围以防止过度设计

    这是最重要的差异化智能体
    """

    def critique(self, scope: Scope, constraints: dict) -> CritiqueResult:
        """
        参数:
            scope: 提议的必须/可选功能
            constraints: {
                "time_hours": 48,
                "team_size": 3,
                "experience": "beginner"
            }

        批判逻辑:
            1. 时间可行性检查
               - 汇总必须功能的估算小时数
               - 如果>可用时间的70%，标记为风险

            2. 技术复杂度检查
               - 如果使用不熟悉的技术发出警告
               - 建议更简单的替代方案

            3. 功能必要性检查
               - 质疑："评委真的在乎这个吗？"
               - 挑战："没有这个能演示吗？"

        返回:
            {
                "warnings": [Warning(...), ...],
                "recommendations": [Recommendation(...), ...],
                "approved": True/False
            }
        """
        pass

    def challenge_technology(self, tech_stack: List[str], experience: str):
        """
        示例对话:

        用户: "我要用Kubernetes"
        批判者: "你要部署多少个服务？"
        用户: "就2个容器"
        批判者: "Docker Compose就够了。仅K8s配置就要8-12小时。"
        """
        pass
```

---

#### 8.4 Time Estimator Agent / 时间估算智能体

**English**:

```python
class TimeEstimator:
    """
    Estimates development time based on historical data
    """

    def estimate(self, features: List[Feature], team: dict) -> Timeline:
        """
        Uses statistical data from similar projects

        Method:
            1. For each feature, find 5 similar implementations
            2. Calculate: mean, median, std dev of completion times
            3. Adjust for team experience:
               - Beginner: +30%
               - Intermediate: baseline
               - Advanced: -20%
            4. Add buffer time (15% for unknowns)

        Returns:
            {
                "features": {
                    "auth": {"min": 2, "expected": 3, "max": 5},
                    "real_time": {"min": 6, "expected": 8, "max": 12}
                },
                "total_hours": 35,
                "confidence": "medium"
            }
        """
        pass
```

**中文**:

```python
class TimeEstimator:
    """
    基于历史数据估算开发时间
    """

    def estimate(self, features: List[Feature], team: dict) -> Timeline:
        """
        使用来自相似项目的统计数据

        方法:
            1. 对每个功能，找到5个相似实现
            2. 计算：完成时间的平均值、中位数、标准差
            3. 根据团队经验调整：
               - 初学者：+30%
               - 中级：基准
               - 高级：-20%
            4. 添加缓冲时间（15%用于未知情况）

        返回:
            {
                "features": {
                    "auth": {"min": 2, "expected": 3, "max": 5},
                    "real_time": {"min": 6, "expected": 8, "max": 12}
                },
                "total_hours": 35,
                "confidence": "medium"
            }
        """
        pass
```

---

#### 8.5 Cost Estimator Agent / 成本估算智能体

**English**:

```python
class CostEstimator:
    """
    Calculates cloud service costs
    """

    PRICING = {
        "heroku": {"hobby": 7, "standard": 25},
        "railway": {"free": 0, "starter": 5},
        "aws_ec2": {"t2_micro": 8.5, "t2_small": 17},
        "vercel": {"hobby": 0, "pro": 20},
        "firebase": {"spark": 0, "blaze_typical": 25}
    }

    def estimate_cost(self, architecture: dict, scale: dict) -> CostBreakdown:
        """
        Args:
            architecture: {
                "backend": "Node.js",
                "database": "PostgreSQL",
                "storage": "S3",
                "cdn": "CloudFlare"
            }
            scale: {
                "users": 100,
                "requests_per_day": 10000,
                "storage_gb": 5
            }

        Returns:
            {
                "monthly_cost": 27,
                "breakdown": {
                    "backend": {"service": "Railway", "cost": 0},
                    "database": {"service": "Supabase", "cost": 0},
                    "storage": {"service": "Cloudinary", "cost": 0},
                    "cdn": {"service": "CloudFlare", "cost": 0}
                },
                "free_tier_limits": "Good for up to 1000 users",
                "scale_to_10k_cost": 89
            }
        """
        pass
```

**中文**:

```python
class CostEstimator:
    """
    计算云服务成本
    """

    PRICING = {
        "heroku": {"hobby": 7, "standard": 25},
        "railway": {"free": 0, "starter": 5},
        "aws_ec2": {"t2_micro": 8.5, "t2_small": 17},
        "vercel": {"hobby": 0, "pro": 20},
        "firebase": {"spark": 0, "blaze_typical": 25}
    }

    def estimate_cost(self, architecture: dict, scale: dict) -> CostBreakdown:
        """
        参数:
            architecture: {
                "backend": "Node.js",
                "database": "PostgreSQL",
                "storage": "S3",
                "cdn": "CloudFlare"
            }
            scale: {
                "users": 100,
                "requests_per_day": 10000,
                "storage_gb": 5
            }

        返回:
            {
                "monthly_cost": 27,
                "breakdown": {
                    "backend": {"service": "Railway", "cost": 0},
                    "database": {"service": "Supabase", "cost": 0},
                    "storage": {"service": "Cloudinary", "cost": 0},
                    "cdn": {"service": "CloudFlare", "cost": 0}
                },
                "free_tier_limits": "支持最多1000用户",
                "scale_to_10k_cost": 89
            }
        """
        pass
```

---

## 9. RAG Implementation / RAG实现 {#rag-implementation}

### 9.1 Chunking Strategy / 分块策略

**English**:

```python
class ProjectChunker:
    """
    Splits project data into semantic chunks for embedding
    """

    def chunk_project(self, project: dict) -> List[Chunk]:
        """
        Each project becomes multiple chunks:

        1. Overview Chunk:
           - Name + tagline + description
           - Use case: Broad similarity search

        2. Tech Stack Chunk:
           - All technologies used
           - Use case: Filter by tech preferences

        3. Feature Chunks (one per feature):
           - Feature name + implementation details + time
           - Use case: Granular feature matching

        4. Timeline Chunk:
           - Hour-by-hour breakdown
           - Use case: Time estimation queries

        5. Lessons Learned Chunk:
           - What worked, what didn't
           - Use case: Avoid common pitfalls

        This allows multi-level retrieval:
        - Coarse: "Find real-time apps"
        - Fine: "How to implement WebSocket with Yjs"
        """
        pass
```

**中文**:

```python
class ProjectChunker:
    """
    将项目数据分割成语义块以进行嵌入
    """

    def chunk_project(self, project: dict) -> List[Chunk]:
        """
        每个项目变成多个块：

        1. 概述块：
           - 名称 + 简介 + 描述
           - 用例：广泛的相似性搜索

        2. 技术栈块：
           - 使用的所有技术
           - 用例：按技术偏好过滤

        3. 功能块（每个功能一个）：
           - 功能名称 + 实现细节 + 时间
           - 用例：细粒度功能匹配

        4. 时间线块：
           - 逐小时分解
           - 用例：时间估算查询

        5. 经验教训块：
           - 什么有效，什么无效
           - 用例：避免常见陷阱

        这允许多级检索：
        - 粗粒度："查找实时应用"
        - 细粒度："如何用Yjs实现WebSocket"
        """
        pass
```

---

### 9.2 Hybrid Search / 混合搜索

**English**:

```python
class HybridSearcher:
    """
    Combines semantic and keyword search
    """

    def search(self, query: str, filters: dict = None) -> List[Result]:
        """
        1. Semantic Search (70% weight):
           - Embed query with OpenAI
           - Cosine similarity in ChromaDB
           - Good for: "apps like Instagram"

        2. Keyword Search (30% weight):
           - BM25 on text fields
           - Good for: "FastAPI + PostgreSQL"

        3. Metadata Filtering:
           - duration_hours <= user_constraint
           - tech_stack ∩ user_preferences != ∅

        4. Reranking (optional):
           - Use Cohere Rerank for final ordering

        5. Diversity:
           - Ensure results aren't too similar
           - MMR (Maximal Marginal Relevance)
        """

        # Pseudocode
        semantic_results = self.vector_db.similarity_search(query, k=20)
        keyword_results = self.bm25_index.search(query, k=20)

        combined = self.merge_results(
            semantic_results, weight=0.7,
            keyword_results, weight=0.3
        )

        filtered = self.apply_filters(combined, filters)
        diverse = self.mmr_rerank(filtered, lambda_param=0.5)

        return diverse[:5]
```

**中文**:

```python
class HybridSearcher:
    """
    结合语义和关键词搜索
    """

    def search(self, query: str, filters: dict = None) -> List[Result]:
        """
        1. 语义搜索（70%权重）：
           - 使用OpenAI嵌入查询
           - ChromaDB中的余弦相似度
           - 适用于："类似Instagram的应用"

        2. 关键词搜索（30%权重）：
           - 文本字段上的BM25
           - 适用于："FastAPI + PostgreSQL"

        3. 元数据过滤：
           - duration_hours <= 用户约束
           - tech_stack ∩ 用户偏好 != ∅

        4. 重排序（可选）：
           - 使用Cohere Rerank进行最终排序

        5. 多样性：
           - 确保结果不太相似
           - MMR（最大边际相关性）
        """

        # 伪代码
        semantic_results = self.vector_db.similarity_search(query, k=20)
        keyword_results = self.bm25_index.search(query, k=20)

        combined = self.merge_results(
            semantic_results, weight=0.7,
            keyword_results, weight=0.3
        )

        filtered = self.apply_filters(combined, filters)
        diverse = self.mmr_rerank(filtered, lambda_param=0.5)

        return diverse[:5]
```

---

### 9.3 Scoring and Ranking / 打分和排序

**English**:

```python
class ProjectRanker:
    """
    Ranks retrieved projects by relevance and quality
    """

    def rank(self, projects: List[Project], query_context: dict) -> List[ScoredProject]:
        """
        Multi-factor scoring:

        1. Similarity Score (40%):
           - Semantic similarity to query

        2. Success Score (25%):
           - Did it win an award?
           - Ranking in competition

        3. Feasibility Score (20%):
           - Time to completion
           - Complexity level

        4. Documentation Quality (10%):
           - Has README?
           - Has code?
           - Has demo?

        5. Recency (5%):
           - Prefer recent projects (newer tech stacks)

        Final Score = weighted sum
        """

        for project in projects:
            score = (
                0.40 * project.similarity +
                0.25 * self.success_score(project) +
                0.20 * self.feasibility_score(project, query_context) +
                0.10 * self.documentation_score(project) +
                0.05 * self.recency_score(project)
            )
            project.final_score = score

        return sorted(projects, key=lambda p: p.final_score, reverse=True)
```

**中文**:

```python
class ProjectRanker:
    """
    按相关性和质量对检索的项目进行排序
    """

    def rank(self, projects: List[Project], query_context: dict) -> List[ScoredProject]:
        """
        多因素评分：

        1. 相似度分数（40%）：
           - 与查询的语义相似度

        2. 成功分数（25%）：
           - 是否获奖？
           - 竞赛中的排名

        3. 可行性分数（20%）：
           - 完成时间
           - 复杂度级别

        4. 文档质量（10%）：
           - 有README吗？
           - 有代码吗？
           - 有demo吗？

        5. 时效性（5%）：
           - 优先选择最近的项目（更新的技术栈）

        最终分数 = 加权和
        """

        for project in projects:
            score = (
                0.40 * project.similarity +
                0.25 * self.success_score(project) +
                0.20 * self.feasibility_score(project, query_context) +
                0.10 * self.documentation_score(project) +
                0.05 * self.recency_score(project)
            )
            project.final_score = score

        return sorted(projects, key=lambda p: p.final_score, reverse=True)
```

---

## 10. MCP Integration / MCP集成 {#mcp-integration}

### 10.1 GitHub MCP Server / GitHub MCP服务器

**English**:

**Purpose**: Generate starter code repositories directly on GitHub

```python
class GitHubMCPIntegration:
    """
    Uses MCP to create repositories with starter code
    """

    def create_starter_repo(self, project_spec: dict) -> str:
        """
        Generates a new GitHub repository with:
        - Boilerplate code
        - Docker setup
        - CI/CD config
        - README with deployment guide

        Returns: GitHub repo URL
        """

        # Use MCP GitHub server
        repo_content = self.generate_boilerplate(project_spec)

        repo_url = mcp.github.create_repository(
            name=f"hackathon-{project_spec['name']}",
            description=project_spec['tagline'],
            private=False,
            files=repo_content
        )

        return repo_url

    def generate_boilerplate(self, spec: dict) -> dict:
        """
        Example for "Real-time chat with React + Node.js":

        Returns:
        {
            "frontend/src/App.jsx": "...",
            "frontend/src/hooks/useWebSocket.js": "...",
            "frontend/package.json": "...",
            "backend/server.js": "...",
            "backend/package.json": "...",
            "docker-compose.yml": "...",
            "README.md": "...",
            ".github/workflows/deploy.yml": "..."
        }
        """
        pass
```

**Why this is valuable**:
- User goes from idea → working codebase in seconds
- No time wasted on project setup
- Best practices baked in (linting, CI/CD)

**中文**:

**目的**：直接在GitHub上生成启动代码仓库

```python
class GitHubMCPIntegration:
    """
    使用MCP创建带有启动代码的仓库
    """

    def create_starter_repo(self, project_spec: dict) -> str:
        """
        生成一个新的GitHub仓库，包含：
        - 样板代码
        - Docker配置
        - CI/CD配置
        - 带部署指南的README

        返回：GitHub仓库URL
        """

        # 使用MCP GitHub服务器
        repo_content = self.generate_boilerplate(project_spec)

        repo_url = mcp.github.create_repository(
            name=f"hackathon-{project_spec['name']}",
            description=project_spec['tagline'],
            private=False,
            files=repo_content
        )

        return repo_url

    def generate_boilerplate(self, spec: dict) -> dict:
        """
        示例："React + Node.js实时聊天"：

        返回：
        {
            "frontend/src/App.jsx": "...",
            "frontend/src/hooks/useWebSocket.js": "...",
            "frontend/package.json": "...",
            "backend/server.js": "...",
            "backend/package.json": "...",
            "docker-compose.yml": "...",
            "README.md": "...",
            ".github/workflows/deploy.yml": "..."
        }
        """
        pass
```

**为什么这很有价值**：
- 用户从想法到可工作的代码库只需几秒钟
- 不浪费时间在项目配置上
- 内置最佳实践（代码检查、CI/CD）

---

### 10.2 Notion MCP Server (Optional) / Notion MCP服务器（可选）

**English**:

**Purpose**: Export analysis report to Notion for team collaboration

```python
class NotionMCPIntegration:
    """
    Exports HackathonCTO analysis to Notion
    """

    def export_to_notion(self, analysis: dict) -> str:
        """
        Creates a Notion page with:
        - Project overview
        - MVP scope (checkboxes)
        - Time estimates (table)
        - Cost breakdown (table)
        - Similar projects (database)
        - Links to starter code

        Returns: Notion page URL
        """

        page = mcp.notion.create_page(
            parent_id="workspace_id",
            title=f"Hackathon Plan: {analysis['project_name']}",
            content=[
                self.overview_block(analysis),
                self.scope_checklist(analysis),
                self.timeline_table(analysis),
                self.cost_table(analysis),
                self.references(analysis)
            ]
        )

        return page.url
```

**Note**: This is lower priority. Only implement if GitHub MCP is done and you have time.

**中文**:

**目的**：将分析报告导出到Notion用于团队协作

```python
class NotionMCPIntegration:
    """
    将HackathonCTO分析导出到Notion
    """

    def export_to_notion(self, analysis: dict) -> str:
        """
        创建一个Notion页面，包含：
        - 项目概述
        - MVP范围（复选框）
        - 时间估算（表格）
        - 成本分解（表格）
        - 相似项目（数据库）
        - 启动代码链接

        返回：Notion页面URL
        """

        page = mcp.notion.create_page(
            parent_id="workspace_id",
            title=f"黑客松计划：{analysis['project_name']}",
            content=[
                self.overview_block(analysis),
                self.scope_checklist(analysis),
                self.timeline_table(analysis),
                self.cost_table(analysis),
                self.references(analysis)
            ]
        )

        return page.url
```

**注意**：这是较低优先级。仅在GitHub MCP完成且有时间时实现。

---

## 11. Development Timeline / 开发时间表 {#development-timeline}

### 10-Day Sprint Plan / 10天冲刺计划

**English**:

```
📅 Day 1-2: Data Collection & Preparation
  ✅ Define project categories (6 types)
  ✅ Manually curate 20 projects per category (120 total)
  ✅ Extract structured data (tech stack, features, time)
  ✅ Store in JSON format
  ✅ Validate data quality

  Deliverable: hackathon_projects.json (120 projects)

📅 Day 3-4: RAG System
  ✅ Setup ChromaDB
  ✅ Implement chunking strategy
  ✅ Generate embeddings (OpenAI)
  ✅ Build hybrid search (semantic + BM25)
  ✅ Test retrieval quality

  Deliverable: Working RAG pipeline

📅 Day 5-6: Multi-Agent System
  ✅ Setup LangGraph
  ✅ Implement Retrieval Agent
  ✅ Implement Scope Agent
  ✅ Implement Critic Agent (CRITICAL)
  ✅ Implement Time Estimator
  ✅ Implement Cost Estimator
  ✅ Agent orchestration workflow

  Deliverable: End-to-end agent system

📅 Day 7: Code Generation & MCP
  ✅ Create boilerplate templates (5 common stacks)
  ✅ Integrate GitHub MCP
  ✅ Test repo generation

  Deliverable: Starter code generator

📅 Day 8: Frontend
  ✅ Build Streamlit interface
  ✅ Input form (project description, constraints)
  ✅ Output display (scope, timeline, costs)
  ✅ Show agent thinking process (optional toggle)

  Deliverable: Web UI

📅 Day 9: Integration & Testing
  ✅ End-to-end testing
  ✅ Fix bugs
  ✅ Performance optimization
  ✅ Add examples/demos

  Deliverable: Stable system

📅 Day 10: Demo Preparation
  ✅ Deploy to Railway/Vercel
  ✅ Record demo video (3-5 min)
  ✅ Prepare presentation slides
  ✅ Write README
  ✅ Create GitHub repo

  Deliverable: Hackathon submission
```

**中文**:

```
📅 第1-2天：数据收集与准备
  ✅ 定义项目类别（6种）
  ✅ 每个类别人工精选20个项目（总计120个）
  ✅ 提取结构化数据（技术栈、功能、时间）
  ✅ 以JSON格式存储
  ✅ 验证数据质量

  交付物：hackathon_projects.json（120个项目）

📅 第3-4天：RAG系统
  ✅ 配置ChromaDB
  ✅ 实现分块策略
  ✅ 生成嵌入（OpenAI）
  ✅ 构建混合搜索（语义 + BM25）
  ✅ 测试检索质量

  交付物：可工作的RAG流水线

📅 第5-6天：多智能体系统
  ✅ 配置LangGraph
  ✅ 实现检索智能体
  ✅ 实现范围智能体
  ✅ 实现批判智能体（关键）
  ✅ 实现时间估算智能体
  ✅ 实现成本估算智能体
  ✅ 智能体编排工作流

  交付物：端到端智能体系统

📅 第7天：代码生成与MCP
  ✅ 创建样板模板（5个常见技术栈）
  ✅ 集成GitHub MCP
  ✅ 测试仓库生成

  交付物：启动代码生成器

📅 第8天：前端
  ✅ 构建Streamlit界面
  ✅ 输入表单（项目描述、约束）
  ✅ 输出显示（范围、时间线、成本）
  ✅ 显示智能体思考过程（可选切换）

  交付物：Web UI

📅 第9天：集成与测试
  ✅ 端到端测试
  ✅ 修复bug
  ✅ 性能优化
  ✅ 添加示例/演示

  交付物：稳定系统

📅 第10天：演示准备
  ✅ 部署到Railway/Vercel
  ✅ 录制演示视频（3-5分钟）
  ✅ 准备演示幻灯片
  ✅ 编写README
  ✅ 创建GitHub仓库

  交付物：黑客松提交
```

---

### Priority Matrix / 优先级矩阵

**English**:

```
Must Have (Core MVP):
  ⭐⭐⭐ Critic Agent (key differentiator)
  ⭐⭐⭐ RAG with 100+ projects
  ⭐⭐⭐ Time estimation
  ⭐⭐ Cost estimation
  ⭐⭐ Scope definition
  ⭐⭐ Basic UI (Streamlit)

Should Have (If time permits):
  ⭐ GitHub MCP integration
  ⭐ Starter code templates
  ⭐ Reranking (Cohere)

Nice to Have (Skip if tight on time):
  - Notion export
  - Team task allocator
  - Advanced UI styling
  - Multiple LLM support
```

**中文**:

```
必须有（核心MVP）:
  ⭐⭐⭐ 批判智能体（关键差异化）
  ⭐⭐⭐ 包含100+项目的RAG
  ⭐⭐⭐ 时间估算
  ⭐⭐ 成本估算
  ⭐⭐ 范围定义
  ⭐⭐ 基础UI（Streamlit）

应该有（如果有时间）:
  ⭐ GitHub MCP集成
  ⭐ 启动代码模板
  ⭐ 重排序（Cohere）

可以有（时间紧张时跳过）:
  - Notion导出
  - 团队任务分配器
  - 高级UI样式
  - 多LLM支持
```

---

## 12. Success Metrics / 成功指标 {#success-metrics}

### For Hackathon Judging / 黑客松评审指标

**English**:

```
1. Technical Complexity (25%):
   ✅ Multi-agent system with LangGraph
   ✅ RAG with hybrid search
   ✅ MCP integration
   ✅ Vector database

2. Innovation (30%):
   ✅ Novel use case (hackathon-specific design advisor)
   ✅ Critic Agent (unique to this product)
   ✅ Time estimation from real data (not guessing)

3. User Value (25%):
   ✅ Solves real pain point
   ✅ Clear target audience
   ✅ Measurable ROI (hours saved)

4. Execution (20%):
   ✅ Working demo
   ✅ Clean UI
   ✅ Good documentation
   ✅ Deployed online
```

**中文**:

```
1. 技术复杂度（25%）:
   ✅ 使用LangGraph的多智能体系统
   ✅ 混合搜索的RAG
   ✅ MCP集成
   ✅ 向量数据库

2. 创新性（30%）:
   ✅ 新颖用例（黑客松专用设计顾问）
   ✅ 批判智能体（本产品独有）
   ✅ 基于真实数据的时间估算（非猜测）

3. 用户价值（25%）:
   ✅ 解决真实痛点
   ✅ 明确目标受众
   ✅ 可衡量的ROI（节省的时间）

4. 执行力（20%）:
   ✅ 可工作的demo
   ✅ 清晰的UI
   ✅ 良好的文档
   ✅ 在线部署
```

---

### User Success Metrics / 用户成功指标

**English**:

If you wanted to measure actual user value (post-hackathon):

```
Primary Metric:
  - Time saved per project planning session
  - Target: Save 4-6 hours vs manual research

Secondary Metrics:
  - % of users who complete their hackathon project
  - User satisfaction (1-5 rating)
  - Adoption rate (returning users)

Validation Questions:
  1. Did users avoid over-engineering? (track Critic warnings)
  2. Were time estimates accurate? (compare predicted vs actual)
  3. Did starter code accelerate development? (survey)
```

**中文**:

如果你想衡量实际用户价值（黑客松之后）：

```
主要指标:
  - 每个项目规划会话节省的时间
  - 目标：比手动研究节省4-6小时

次要指标:
  - 完成黑客松项目的用户百分比
  - 用户满意度（1-5评分）
  - 采用率（回头用户）

验证问题:
  1. 用户是否避免了过度设计？（跟踪批判警告）
  2. 时间估算准确吗？（比较预测vs实际）
  3. 启动代码是否加速了开发？（调查）
```

---

## 13. Competitive Analysis / 竞品分析 {#competitive-analysis}

### Comparison / 对比

**English**:

| Feature | ChatGPT | System Design Primer | HackathonCTO |
|---------|---------|---------------------|--------------|
| **Target Audience** | Everyone | Interview prep | Hackathon participants |
| **Scope Guidance** | ❌ Gives ideal solution | ❌ Production-scale | ✅ MVP scope only |
| **Time Estimates** | ❌ Generic | ❌ None | ✅ Data-driven |
| **Cost Transparency** | ❌ No | ❌ No | ✅ Yes |
| **Critic Thinking** | ❌ No | ❌ No | ✅ Yes (core feature) |
| **Starter Code** | ⚠️ Generic snippets | ❌ No | ✅ Full templates |
| **Real Examples** | ⚠️ Hypothetical | ✅ Some | ✅ 100+ real projects |
| **Feasibility Check** | ❌ No | ❌ No | ✅ Yes |

**中文**:

| 功能 | ChatGPT | 系统设计指南 | HackathonCTO |
|------|---------|-------------|--------------|
| **目标受众** | 所有人 | 面试准备 | 黑客松参赛者 |
| **范围指导** | ❌ 给出理想方案 | ❌ 生产规模 | ✅ 仅MVP范围 |
| **时间估算** | ❌ 通用 | ❌ 无 | ✅ 数据驱动 |
| **成本透明度** | ❌ 无 | ❌ 无 | ✅ 有 |
| **批判性思维** | ❌ 无 | ❌ 无 | ✅ 有（核心功能） |
| **启动代码** | ⚠️ 通用片段 | ❌ 无 | ✅ 完整模板 |
| **真实案例** | ⚠️ 假设性的 | ✅ 一些 | ✅ 100+真实项目 |
| **可行性检查** | ❌ 无 | ❌ 无 | ✅ 有 |

---

## Appendix / 附录

### A. Sample Output / 示例输出

**English**:

```
USER INPUT:
"Build a collaborative task management app like Trello, 48 hours,
3-person team (2 backend, 1 frontend), Python + React"

═══════════════════════════════════════════════════════════════

HACKATHONCTO OUTPUT:

🔍 Found 3 Similar Winning Projects:
  1. "TaskFlow" - TreeHacks 2023 Winner
     - 36 hours, 3 people, Python + React
     - Tech: FastAPI, PostgreSQL, Socket.io
     - Key feature: Real-time drag-and-drop

  2. "CollabBoard" - HackMIT 2024 Top 10
     - 48 hours, 4 people, Django + Vue
     - Tech: Django Channels, Redis

  3. "QuickKanban" - MLH Fellowship Project
     - 24 hours, 2 people, Flask + React
     - Tech: Flask-SocketIO, SQLite

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ MVP Scope (Must-Have):

  1. Board & Lists
     - Create/delete boards
     - Add/remove lists
     - Time: 4 hours
     - Reference: All 3 projects had this

  2. Tasks (Cards)
     - Create/edit/delete tasks
     - Assign to users
     - Time: 6 hours
     - Reference: Core feature in all projects

  3. Real-time Updates
     - Live sync when tasks move
     - Use Socket.io (easier than Django Channels)
     - Time: 8 hours
     - Reference: TaskFlow used Socket.io, took 7h

  4. Basic Auth
     - Email/password login
     - Use Firebase Auth (2h) or Roll your own (6h)
     - Recommended: Firebase
     - Time: 2 hours

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔶 Nice-to-Have (If time permits):

  - Task labels/tags (+2 hours)
  - File attachments (+4 hours, risky)
  - Comments on tasks (+3 hours)

Recommendation: Skip all of these. Focus on polish instead.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

❌ Skip (Not worth it):

  - Rich text editor for task descriptions
    Reason: Takes 4-6 hours, judges don't care
    Use plain text instead

  - Task dependencies / critical path
    Reason: Complex logic, low demo value

  - Email notifications
    Reason: Not visible in demo
    Focus on in-app notifications only

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🤔 Critic Agent Questions:

Q: Why Python backend instead of Node.js?
A: Socket.io is easier with Node.js (same language as frontend)
   Recommendation: Consider switching to Node.js + Express
   Time saved: 2-3 hours (no CORS issues)

Q: Do you really need real-time sync?
A: 2 of 3 winning projects had it. Impressive for demos.
   But: Adds 8 hours of complexity.
   Alternative: Use polling every 5 seconds (2 hours to implement)
   Decision: Your call. Real-time is cooler but riskier.

Q: PostgreSQL or SQLite?
A: For 48 hours, SQLite is sufficient.
   QuickKanban used SQLite, no issues.
   Recommendation: Start with SQLite, switch later if needed.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⏰ Time Estimate:

Day 1 (24 hours):
  Hour 0-4:   Setup + Database schema
  Hour 4-10:  Backend APIs (boards, lists, tasks)
  Hour 10-12: Frontend boilerplate + routing
  Hour 12-18: Board UI components
  Hour 18-24: Drag-and-drop functionality

Day 2 (24 hours):
  Hour 0-8:   Real-time sync integration
  Hour 8-10:  Authentication
  Hour 10-14: Bug fixes + edge cases
  Hour 14-20: UI polish + responsive design
  Hour 20-22: Deploy to Railway
  Hour 22-24: Prepare demo + slides

Total: 48 hours (fully allocated)
Buffer: 0 hours ⚠️ (tight schedule)

Recommendation: Cut real-time feature if falling behind.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💰 Cost Estimate:

Backend:
  - Railway (Free tier): $0/month
  - Good for up to 500 users

Database:
  - SQLite (file-based): $0/month
  - Or Railway PostgreSQL: $0/month (free tier)

Frontend:
  - Vercel (Free tier): $0/month

Authentication:
  - Firebase Auth (Free): $0/month (up to 50k users)

File Storage (if you add attachments):
  - Cloudinary (Free): $0/month (25GB)

Total: $0/month ✅

Scale to 10k users: ~$20/month (Railway Starter)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🚀 Starter Code:

Option 1: Use our generated template
  → Click here to create GitHub repo with boilerplate

Option 2: Use existing open-source project as base
  → QuickKanban repo: github.com/xxx/quickkanban
    (24-hour project, minimal, easy to understand)

Recommended: Option 1 (saves 4-6 hours)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Risk Assessment:

🔴 High Risk:
  - Real-time sync (complex, 8 hours)
    Mitigation: Have polling as backup

🟡 Medium Risk:
  - Drag-and-drop UI (tricky on mobile)
    Mitigation: Use library (react-beautiful-dnd)

🟢 Low Risk:
  - Basic CRUD operations (well-understood)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 Final Recommendation:

Your plan is FEASIBLE but TIGHT.

Key Advice:
  1. Switch to Node.js backend (easier real-time)
  2. Use Firebase Auth (don't build auth yourself)
  3. Start with SQLite (don't over-engineer DB)
  4. Use starter template (save 6 hours)
  5. Have a backup plan: skip real-time if behind schedule

Predicted Success Rate: 75%
  (Based on 3 similar projects, all completed on time)

Good luck! 🚀

[Export to Notion] [Generate Starter Repo]
```

---

### B. File Structure / 文件结构

**English**:

```
hackathon-cto/
├── README.md
├── requirements.txt
├── .env.example
├── docker-compose.yml
│
├── data/
│   ├── projects/
│   │   ├── raw/               # Raw scraped data
│   │   └── processed/         # Cleaned JSON files
│   └── embeddings/            # Vector database files
│
├── src/
│   ├── agents/
│   │   ├── retrieval.py       # Retrieval Agent
│   │   ├── scope.py           # Scope Agent
│   │   ├── critic.py          # Critic Agent ⭐
│   │   ├── time_estimator.py  # Time Estimator
│   │   ├── cost_estimator.py  # Cost Estimator
│   │   └── code_gen.py        # Code Generator
│   │
│   ├── rag/
│   │   ├── chunker.py         # Document chunking
│   │   ├── embedder.py        # Generate embeddings
│   │   ├── retriever.py       # Hybrid search
│   │   └── ranker.py          # Score and rank
│   │
│   ├── mcp/
│   │   ├── github_client.py   # GitHub MCP integration
│   │   └── notion_client.py   # Notion MCP (optional)
│   │
│   ├── templates/             # Code templates
│   │   ├── react-node/
│   │   ├── python-fastapi/
│   │   ├── nextjs-supabase/
│   │   └── ...
│   │
│   └── app.py                 # Streamlit UI
│
├── scrapers/                  # Data collection (optional)
│   ├── devpost_scraper.py
│   └── github_scraper.py
│
└── tests/
    ├── test_agents.py
    └── test_rag.py
```

---

### C. Key Dependencies / 关键依赖

```yaml
python: 3.11+

Core:
  - langchain
  - langgraph
  - anthropic  # Claude API

RAG:
  - chromadb
  - openai  # For embeddings
  - sentence-transformers  # Alternative embeddings

Web:
  - streamlit
  - fastapi  # If building API

Data:
  - beautifulsoup4  # Scraping
  - requests
  - pandas

MCP:
  - mcp  # Model Context Protocol SDK

Dev:
  - pytest
  - ruff  # Linting
  - black  # Formatting
```

---

## Final Thoughts / 最后的想法

**English**:

This design doc outlines a **focused, achievable hackathon project** that:

1. ✅ **Solves a real problem**: Hackathon participants struggle with scoping
2. ✅ **Has clear differentiation**: Critic Agent + time estimates from real data
3. ✅ **Demonstrates technical depth**: Multi-agent + RAG + MCP
4. ✅ **Is feasible in 10 days**: Prioritized features, manual curation over scraping
5. ✅ **Has demo appeal**: Clear before/after, visual UI, generates actual code

**Key Success Factors**:
- The **Critic Agent** is your secret weapon - emphasize it in demos
- **Quality > Quantity** for data (100 good projects > 1000 mediocre)
- **MCP integration** shows you're using cutting-edge tools
- **Working demo** beats perfect code

**Remember**: The goal is to win a hackathon, not build a production startup. Keep it simple, make it work, make it impressive.

Good luck! 加油！🚀

**中文**:

这份设计文档概述了一个**专注、可实现的黑客松项目**，它：

1. ✅ **解决真实问题**：黑客松参赛者在范围界定上很挣扎
2. ✅ **有清晰的差异化**：批判智能体 + 基于真实数据的时间估算
3. ✅ **展示技术深度**：多智能体 + RAG + MCP
4. ✅ **10天内可行**：优先级功能，人工精选而非爬取
5. ✅ **演示吸引力**：清晰的前后对比，可视化UI，生成实际代码

**关键成功因素**：
- **批判智能体**是你的秘密武器 - 在演示中强调它
- **质量>数量**用于数据（100个好项目 > 1000个平庸项目）
- **MCP集成**展示你在使用前沿工具
- **可工作的演示**胜过完美的代码

**记住**：目标是赢得黑客松，而不是构建一个生产级创业公司。保持简单，让它工作，让它令人印象深刻。

祝你好运！加油！🚀
