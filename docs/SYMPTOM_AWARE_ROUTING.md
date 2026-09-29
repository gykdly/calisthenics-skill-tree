# 症状敏感动作与绕路机制

Skill Graph 需要允许用户对某个动作标记：

- comfortable
- caution
- symptom_provoking
- bypassed

一旦标记 `symptom_provoking`：
1. 该节点不再作为必须完成的硬门槛
2. 系统寻找相同能力标签的替代路径
3. 显示“替代路线可达”的后续技能
4. 不把绕过动作显示为“失败”

## 示例：核心压缩路线

传统路线可以包含：

```
Hanging Knee Raise -> Hanging Leg Raise
```

但 L-Sit 不应该强制依赖这条路线。

另一条路线可以是：

```
Dead Bug
  + Support Hold
  + Seated Compression Lift
        ↓
     Tuck L-Sit
        ↓
       L-Sit
```

重点是证明相应能力，而不是完成某个唯一动作。

## 安全边界

仓库里的 sensitivity 标签只是训练路线设计信息，不承担诊断功能。
如果某动作诱发或加重疼痛、麻木、放射症状或力量异常，应停止把该动作作为当天的“解锁任务”，并根据个人情况评估。
