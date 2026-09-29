# Calisthenics Skill Graph

一个“数据先行”的徒手健身技能图谱项目。

目标不是画一棵固定路线的树，而是建立一个可以持续扩展的 **Skill Graph**：

- 先有技能库，再组装技能树
- 一个目标允许多条有效路线
- 支持主线、支线、辅助节点和“死胡同技能”
- 高阶技能可以有多个前置条件
- 某个动作不适合时，可以绕路，不让整条路线卡死
- 解锁取决于“前置 + 表现标准 + 动作质量”，不是手工随便点亮
- UI 最后做；当前阶段优先把动作、能力、关系和证据做扎实

## 当前阶段

**Phase 0 — 数据模型 / 初始技能库**

目前先建立：

- `data/skills.json`：技能库
- `data/abilities.json`：能力标签库
- `data/unlock_rules.json`：解锁逻辑
- `data/relations.json`：辅助、替代、跨树关系
- `data/benchmarks.json`：解锁/掌握标准（当前为 draft）
- `data/sources.json`：参考资料登记
- `schemas/`：数据格式约束
- `scripts/validate.py`：一致性检查

## 核心原则

> 条条大路通罗马。技能目标可以固定，达到目标的路径不必只有一条。

详见：
- [设计原则](docs/DESIGN_PRINCIPLES.md)
- [数据架构](docs/ARCHITECTURE.md)
- [来源与核证策略](docs/SOURCE_POLICY.md)
- [症状敏感动作与绕路机制](docs/SYMPTOM_AWARE_ROUTING.md)

## 后续阶段

1. 扩充技能库到 150–300 个动作
2. 逐条核对书籍/权威资料，确认 progression 和 mastery gate
3. 建立完整 Skill Graph
4. 个人进度与训练记录
5. 目标追踪 / 推荐下一节点
6. 最后再做游戏化视觉 UI
