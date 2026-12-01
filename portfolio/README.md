# hammer_occlusion

From the repo root, install NumPy in your environment and run the synthetic observation tests.

```bash
python -m pip install numpy
python -B -m unittest discover -s portfolio -v
python portfolio/hammer_occlusion.py observation.npz occluded.npz --seed 7 --removed-count 64
```

The CLI accepts an NPZ with `point_cloud` (512×3) and `agent_pos` (24), per the upstream Adroit hammer config. It preserves additional arrays. The number of removed rows stays explicit and the original input is unmodified. Generate a separate NPZ for each experimental condition and pass its observation to the DP3 input pipeline. The test generates its own fixture without MuJoCo and does not evaluate policy performance.

Upstream contract reference: [3D-Diffusion-Policy/diffusion_policy_3d/config/task/adroit_hammer.yaml](https://github.com/YanjieZe/3D-Diffusion-Policy/tree/47385d9d6f5bde3f2ebdf2400ecb8261cc9e6b97).
