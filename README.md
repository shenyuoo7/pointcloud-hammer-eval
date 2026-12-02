# 灵巧手敲钉任务点云遮挡对照样本生成系统

为 DP3 灵巧手策略构造局部视野受阻的观测样本。以同一帧点云生成原始与遮挡输入，保持点数和手部状态一致，可用于后续控制变量实验。

**[查看核心源码 · `hammer_occlusion.py`](hammer_occlusion.py)**

[test_portfolio.py](test_portfolio.py)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python -m pip install numpy
python -B -m unittest discover -s . -v
```

## 验证范围

对一帧合成点云遮去 64 个相邻点，输出仍为 512×3，24 维手部状态逐项一致。用随机种子 7 重做扰动，两次输出的点云逐点相同。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 3D-Diffusion-Policy。[来源与对应版本](UPSTREAM.md)
