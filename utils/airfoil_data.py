"""Dataset and data loaders for the 128x128 airfoil flow data."""
import glob
import os

import numpy as np
import torch
from torch.utils.data import DataLoader, Dataset, random_split

EPS = 1e-8  # avoids dividing by zero for constant channels


def find_split_dir(root, split):
    """Find a folder called `split` ('train' or 'test') anywhere under root."""
    for dirpath, dirnames, _ in os.walk(root):
        if split in dirnames:
            return os.path.join(dirpath, split)
    raise FileNotFoundError(f"No folder named '{split}' under {root}")


def load_npz(path):
    """Load the first array in an npz file as float32, shape (6, 128, 128)."""
    with np.load(path) as f:
        arr = f[f.files[0]]
    return arr.astype(np.float32)


def compute_stats(files):
    """Per-channel mean and std over all files (6 channels: 3 inputs + 3 targets)."""
    total = np.zeros(6, dtype=np.float64)
    total_sq = np.zeros(6, dtype=np.float64)
    count = 0
    for f in files:
        a = load_npz(f).astype(np.float64)
        total += a.sum(axis=(1, 2))
        total_sq += (a ** 2).sum(axis=(1, 2))
        count += a.shape[1] * a.shape[2]
    mean = total / count
    std = np.sqrt(np.maximum(total_sq / count - mean ** 2, 0))
    return {"mean": mean.astype(np.float32), "std": std.astype(np.float32)}


def get_stats(root):
    """Load stats from root/stats.npz, computing them from the train split once."""
    path = os.path.join(root, "stats.npz")
    if os.path.exists(path):
        with np.load(path) as f:
            return {"mean": f["mean"], "std": f["std"]}
    files = sorted(glob.glob(os.path.join(find_split_dir(root, "train"), "*.npz")))
    stats = compute_stats(files)
    np.savez(path, **stats)
    return stats


class AirfoilDataset(Dataset):
    """Returns (inputs[3,128,128], targets[3,128,128]) as float32 tensors."""

    def __init__(self, root, split="train", normalize=True, stats=None):
        assert split in ("train", "test")
        folder = find_split_dir(root, split)
        self.files = sorted(glob.glob(os.path.join(folder, "*.npz")))
        if not self.files:
            raise FileNotFoundError(f"No .npz files in {folder}")
        self.normalize = normalize
        # The test split reuses the train statistics (never its own).
        self.stats = (stats if stats is not None else get_stats(root)) if normalize else None

    def __len__(self):
        return len(self.files)

    def __getitem__(self, i):
        a = load_npz(self.files[i])
        if self.normalize:
            mean = self.stats["mean"].reshape(6, 1, 1)
            std = self.stats["std"].reshape(6, 1, 1)
            a = (a - mean) / (std + EPS)
        a = torch.from_numpy(a)
        return a[:3], a[3:6]


def denormalize(targets, stats):
    """Undo normalisation of target fields. targets: [B,3,H,W] or [3,H,W]."""
    mean = torch.as_tensor(stats["mean"][3:6], dtype=targets.dtype, device=targets.device)
    std = torch.as_tensor(stats["std"][3:6], dtype=targets.dtype, device=targets.device)
    return targets * (std.view(3, 1, 1) + EPS) + mean.view(3, 1, 1)


def get_loaders(root, batch_size, val_fraction=0.1, seed=0):
    """Return (train_loader, val_loader, test_loader). Val is split from train."""
    stats = get_stats(root)
    full_train = AirfoilDataset(root, "train", True, stats)
    test_set = AirfoilDataset(root, "test", True, stats)
    n_val = int(len(full_train) * val_fraction)
    gen = torch.Generator().manual_seed(seed)
    train_set, val_set = random_split(full_train, [len(full_train) - n_val, n_val], generator=gen)
    return (DataLoader(train_set, batch_size, shuffle=True),
            DataLoader(val_set, batch_size, shuffle=False),
            DataLoader(test_set, batch_size, shuffle=False))
