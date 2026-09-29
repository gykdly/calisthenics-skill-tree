# 数据架构

## 为什么拆成多个文件

### skills.json
只回答：**这个动作是什么？**

不在这里硬编码它一定通向谁。

### abilities.json
动作背后的能力标签，例如：
- 垂直拉力
- 直臂推力
- 核心压缩
- 肩胛控制
- 平衡
- 单腿力量

### unlock_rules.json
只回答：**什么时候允许解锁这个动作？**

支持嵌套逻辑：
- AND
- OR
- skill mastery
- ability threshold（后续）

### relations.json
不影响强制解锁，但用于图谱表达：
- support：辅助
- alternative：替代路线
- synergy：协同
- related：一般相关

### benchmarks.json
只回答：**怎样算掌握？**

标准和技能本身分开，方便以后改阈值而不污染技能库。

## UI 层

后续网页只消费这些数据：

```
Skill Library
    +
Unlock Rules
    +
Relations
    +
User Progress
    ↓
Interactive Skill Graph
```

这样可以同时生成：
- 全地图
- 目标路线
- 当前可挑战节点
- 个人已点亮地图
- 腰椎/肩/腕敏感过滤视图
