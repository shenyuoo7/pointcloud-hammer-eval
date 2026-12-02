# 灵巧手敲钉任务点云遮挡对照样本生成系统

为 DP3 灵巧手策略构造局部视野受阻的观测样本。以同一帧点云生成原始与遮挡输入，保持点数和手部状态一致，可用于后续控制变量实验。

## 系统源码

系统采用 [3D-Diffusion-Policy](https://github.com/YanjieZe/3D-Diffusion-Policy/tree/47385d9d6f5bde3f2ebdf2400ecb8261cc9e6b97) 的源码快照，点击下列目录或文件即可查看实现。

- [点云策略与训练](3D-Diffusion-Policy)
- [训练与评测启动](scripts)
- [点云可视化](visualizer)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `hammer_occlusion.py`](project-extensions/pointcloud-hammer-eval/hammer_occlusion.py)**

[扩展说明、输入样例及运行步骤](project-extensions/pointcloud-hammer-eval/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/pointcloud-hammer-eval`。

