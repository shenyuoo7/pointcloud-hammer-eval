# 灵巧手敲钉任务点云遮挡对照样本生成系统

3D Diffusion Policy（DP3）在 Adroit 敲钉任务中使用 512 个三维点和 24 维手部状态作为观测，策略将观测编码为条件，逐步去噪生成动作序列，每一步包含 26 个控制量。要检查策略对局部遮挡是否敏感，可以先从同一帧制作原始和遮挡两个输入，再交给同一策略运行。本工具负责这一步离线样本制备，输出扰动后的观测和被移除的原始点索引，便于复查两次实验究竟改了哪些点。

## 局部遮挡如何保留输入形状

程序按种子抽取一个中心点，将所有点按距中心的欧氏距离稳定排序，再移除排在最前的一组点。留下的点维持原有相对顺序，再从中有放回抽样，补足到 512 行。这样模型仍可按原始张量形状读入观测，被遮挡的局部区域则失去了原有采样。手部状态和额外数组随观测原样传递。

测试在一条直线上生成 512 个点，第 `i` 行坐标为 `(i, 0, 1)`，手部状态全为零。设种子 7、移除数 64，选中的中心索引为 483，移除原始索引 448 至 511。结果仍为 `512 × 3`，上述 64 个横坐标都从输出中消失。同样的输入和种子得到逐点相同的结果，这个检查无需训练权重或 MuJoCo。

## 在仓库根目录复现合成帧

从仓库根目录用 Python 3.11 或以上版本运行。示例打印中心索引、移除数量和索引范围，再核对点云形状与手部状态。最后两项测试覆盖可复现性和输入维度错误。

```sh
cd project-extensions/pointcloud-hammer-eval
python -m pip install numpy
python -B - <<'PY'
import numpy as np
from hammer_occlusion import occlude

xyz = np.column_stack((np.arange(512), np.zeros(512), np.ones(512))).astype("float32")
frame = {"point_cloud": xyz, "agent_pos": np.zeros(24, dtype="float32")}
result, meta = occlude(frame, removed_count=64, seed=7)
removed = meta["removed_indices"]
print("center:", meta["center_index"], "removed:", len(removed), "range:", min(removed), max(removed))
print("shape:", result["point_cloud"].shape)
print("hand state unchanged:", np.array_equal(frame["agent_pos"], result["agent_pos"]))
PY
python -B -m unittest discover -s . -v
```

文件入口 `hammer_occlusion.py` 读取含 `point_cloud`、`agent_pos` 的 NPZ，将结果写入新的 NPZ，并在终端打印中心和移除索引。移除数允许 0 至 511，至少保留一个可用于补点的原始点。输出文件已存在时会报错，便于保留实验输入和已有结果。
