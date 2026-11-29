---
name: zongyuan-omni-memory
description: 元枢体系的全域记忆层：各节点记忆统一入册、链式可溯、跨节点超集归并、摘要比对相通，纯标准库。需要跨节点记忆统一、取忆或记忆对账时使用。
---

# 宗源·全域记忆

## 何时使用

- 需要把各节点记忆统一入册、防篡可溯时
- 需要跨节点归并记忆、比对两册是否相通时

## 快速开始

```python
from omni_memory import OmniMemory

m = OmniMemory()
m.remember("lingguang", "事件", tags=["t"])
m.recall(keyword="事件")   # 忆
m.trace()                  # 溯
m.converge(other.export()) # 通
m.digest()                 # 摘
```

## 算子

| 算子 | 职责 |
|------|------|
| remember | 记：入册挂钩 |
| recall | 忆：时间序取忆 |
| trace | 溯：篡改现形 |
| converge | 通：超集归并 |
| digest | 摘：相通比对 |
