# pairwise-brushed-anodize

## 领域

游戏、图形与多媒体

## 主题

拉丝阳极氧化面板的各向异性着色

## 说明

切线手性一致、氧化膜厚度采样、高光抗锯齿。

初始状态下 `graphics/anodize.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
