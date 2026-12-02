"""Apply a seeded local occlusion to a DP3 Adroit hammer observation."""
import argparse
import json
from pathlib import Path

import numpy as np


def occlude(observation, removed_count, seed):
    cloud = np.asarray(observation["point_cloud"])
    agent_pos = np.asarray(observation["agent_pos"])
    if cloud.shape != (512, 3) or agent_pos.shape != (24,):
        raise ValueError("expected DP3 hammer point_cloud (512, 3) and agent_pos (24,)")
    for array in (cloud, agent_pos):
        if array.dtype.kind not in "fiu" or not np.isfinite(array).all():
            raise ValueError("point_cloud and agent_pos must contain finite real values")
    if type(removed_count) is not int or not 0 <= removed_count < len(cloud):
        raise ValueError("removed_count must be an integer in [0, 511]")
    if type(seed) is not int or seed < 0:
        raise ValueError("seed must be a nonnegative integer")
    if not removed_count:
        return {**observation, "point_cloud": cloud.copy()}, {"removed_indices": [], "center_index": None}

    random = np.random.default_rng(seed)
    center_index = int(random.integers(len(cloud)))
    xyz = cloud.astype(np.float64, copy=False)
    distances = np.linalg.norm(xyz - xyz[center_index], axis=1)
    removed = np.argsort(distances, kind="stable")[:removed_count]
    mask = np.ones(len(cloud), dtype=bool)
    mask[removed] = False
    surviving = cloud[mask]
    replacements = surviving[random.choice(len(surviving), removed_count, replace=True)]
    output = np.concatenate((surviving, replacements), axis=0)
    return {**observation, "point_cloud": output}, {
        "removed_indices": removed.tolist(), "center_index": center_index,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observation", type=Path, help="NPZ with point_cloud and agent_pos arrays")
    parser.add_argument("output", type=Path, help="new NPZ file")
    parser.add_argument("--removed-count", type=int, default=64)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    with np.load(args.observation, allow_pickle=False) as arrays:
        output, metadata = occlude(dict(arrays), args.removed_count, args.seed)
    with args.output.open("xb") as destination:
        np.savez(destination, **output)
    print(json.dumps(metadata))


if __name__ == "__main__":
    main()
