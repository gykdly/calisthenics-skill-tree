# 设计原则

## 1. 技能库先于技能树

技能树只是 Skill Library + Dependency Rules 的一种可视化。

避免为了“画得像树”而发明假的前置关系。

## 2. 条条大路通罗马

高级技能允许：

- `A -> C`
- `B -> C`
- `A OR B -> C`
- `A + B -> C`
- 某条路线不适合时走替代路线

## 3. 允许支线和死胡同

不是每个动作都必须服务于 Full Planche / Front Lever 等终极目标。

技能可以只是：
- 前中期实用
- 强化某个能力
- 有趣
- 独立成就
- 辅助其他路线

## 4. 解锁不是“点击即得”

节点状态建议：

- locked：前置不足
- available：前置已满足，可开始挑战
- training：正在练
- mastered：达到标准并确认动作质量
- bypassed：因个体限制采用替代路线绕过

## 5. 条件必须有证据等级

每个 benchmark 标记：

- `verified_source`
- `derived_consensus`
- `coach_judgement`
- `draft_needs_verification`

当前仓库初始阈值均以 draft 处理，后续逐条核证。

## 6. 身体反馈高于图谱完整性

任何技能节点都不能因为“树上必须经过”而强迫用户练会。

系统需要支持：
- 症状敏感标记
- 替代路线
- 永久绕过
- 个体禁用
