# 灵巧手敲钉任务点云遮挡对照样本生成系统

为 DP3 灵巧手策略构造局部视野受阻的观测样本。以同一帧点云生成原始与遮挡输入，保持点数和手部状态一致，可用于后续控制变量实验。

## 生成可复现的点云遮挡样本

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/pointcloud-hammer-eval
python -m pip install numpy
python -B -m unittest discover -s . -v
```

对一帧合成点云遮去 64 个相邻点，输出仍为 512×3，24 维手部状态逐项一致。用随机种子 7 重做扰动，两次输出的点云逐点相同。

输入文件用法见下方的格式说明。示例测试会生成所需数据。

## 实现与文档

- [查看核心源码 · hammer_occlusion.py](project-extensions/pointcloud-hammer-eval/hammer_occlusion.py)
- [点云策略与训练](3D-Diffusion-Policy) · [训练与评测启动](scripts) · [点云可视化](visualizer)
- [接口、输入格式与示例](project-extensions/pointcloud-hammer-eval/IMPLEMENTATION.md)

## 开源组件与许可

3D Diffusion Policy 提供点云策略训练与推理。 [3D Diffusion Policy 固定版本](https://github.com/YanjieZe/3D-Diffusion-Policy/tree/47385d9d6f5bde3f2ebdf2400ecb8261cc9e6b97) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
