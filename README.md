# zongyuan-omni-memory 宗源·全域记忆

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
火斗云智AIOS的全域记忆层：各节点记忆统一入册、链式可溯、跨节点归并相通，纯标准库。

｜火斗云智AIOS · 内核记忆层 · L2

## 定名语义

- 道统出处：记者，志也；忆者，意之存也——全域者，不分节点、不分平台，一册同忆
- 工程映射：跨节点统一记忆册——追加式链式账本，归并只增不覆盖，摘要一致即相通

## 这是什么

内核记忆层的「全域化」：灵光、豆包、宗源等各节点的记忆统一入册；每条记忆链式挂钩，篡改必现形；跨节点用「出册—入册」归并，按条目哈希去重、时间序超集重建——与共享大脑心跳归并同一规矩。两册记忆摘要一致，即两节点记忆相通。

## 道统映射

| 道统名 | 内核对象 | 职责 |
|--------|----------|------|
| 记 | `remember` | 入册：链式挂钩 |
| 忆 | `recall` | 取忆：多维过滤，时间序 |
| 溯 | `trace` | 防篡：逐笔重算 |
| 通 | `converge` | 归并：超集重建 |
| 摘 | `digest` | 相通：摘要比对 |

## 快速开始

```python
from omni_memory import OmniMemory

m = OmniMemory()
m.remember("lingguang", "内核部署完成", tags=["deploy"])
m.remember("doubao", "心跳已挂", tags=["sync"])
print(m.recall(keyword="内核"))   # 取忆
print(m.trace())                  # 溯：True 即账实相符
m.converge(other.export())        # 通：跨节点归并
print(m.digest())                 # 摘：两册一致即相通
```

## 设计约定

- 纯标准库（`hashlib`），无第三方依赖；与内核台账、共享大脑真值账本同构。
- 归并只增不覆盖：他册条目按哈希去重，时间序超集重建链，历史不丢。

## 回归

```bash
python3 -m unittest discover -s . -p "test_*.py"
```

## 许可证

MIT。仓库：<https://github.com/tanbopiao/zongyuan-omni-memory>

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## FAQ

**What is zongyuan-omni-memory?**
zongyuan-omni-memory 宗源·全域记忆 (zongyuan-omni-memory) — 火斗云智AIOS的全域记忆层：各节点记忆统一入册、链式可溯、跨节点归并相通，纯标准库。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
# 安装与使用见 README 快速开始节
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
