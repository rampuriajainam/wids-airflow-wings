"""Self-test with synthetic data. Run: python test_utils.py"""
import os
import sys
import tempfile

import matplotlib
matplotlib.use("Agg")
import numpy as np
import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from airfoil_data import AirfoilDataset, denormalize, get_loaders
from download_data import find_split_dirs, safe_extract
from metrics import per_channel_report, relative_l2
from plotting import plot_prediction, plot_sample


def make_files(folder, n, rng, key):
    os.makedirs(folder)
    yy, xx = np.mgrid[0:128, 0:128]
    for i in range(n):
        a = rng.normal(size=(6, 128, 128)).astype(np.float32) * [[[1]], [[2]], [[1]], [[5]], [[3]], [[4]]]
        a[:3] += np.array([10, 1, 0], dtype=np.float32).reshape(3, 1, 1)
        a[2] = ((xx - 64) ** 2 / 400 + (yy - 64) ** 2 / 50 < 1).astype(np.float32)
        np.savez(os.path.join(folder, f"s{i}.npz"), **{key: a})


def main():
    rng = np.random.default_rng(0)
    with tempfile.TemporaryDirectory() as tmp:
        # nested layout on purpose, to test the recursive search
        make_files(os.path.join(tmp, "data", "sub", "train"), 16, rng, "a")
        make_files(os.path.join(tmp, "data", "sub", "test"), 4, rng, "other_key")
        root = os.path.join(tmp, "data")

        assert set(find_split_dirs(root)) == {"train", "test"}

        ds = AirfoilDataset(root, "train")
        x, y = ds[0]
        assert x.shape == (3, 128, 128) and y.shape == (3, 128, 128)
        assert x.dtype == torch.float32 and y.dtype == torch.float32
        assert os.path.exists(os.path.join(root, "stats.npz"))
        te = AirfoilDataset(root, "test")
        assert len(te) == 4 and len(ds) == 16
        # normalised targets should be roughly mean 0, std 1 over the train split
        ys = torch.stack([ds[i][1] for i in range(len(ds))])
        assert abs(ys.mean().item()) < 0.1 and abs(ys.std().item() - 1) < 0.1

        # denormalize should recover the raw values
        raw = AirfoilDataset(root, "train", normalize=False)
        back = denormalize(y, ds.stats)
        assert torch.allclose(back, raw[0][1], atol=1e-3)

        tr, va, tt = get_loaders(root, batch_size=4, val_fraction=0.25, seed=0)
        xb, yb = next(iter(tr))
        assert xb.shape == (4, 3, 128, 128)
        assert len(tr.dataset) == 12 and len(va.dataset) == 4 and len(tt.dataset) == 4
        tr2, va2, _ = get_loaders(root, 4, 0.25, seed=0)
        assert va.dataset.indices == va2.dataset.indices  # seeded split repeats

        # plots
        f1 = plot_sample(x, y, save_path=os.path.join(tmp, "sample.png"))
        pred = y + 0.1 * torch.randn_like(y)
        f2 = plot_prediction(y, pred, save_path=os.path.join(tmp, "pred.png"))
        assert os.path.getsize(os.path.join(tmp, "sample.png")) > 0
        assert os.path.getsize(os.path.join(tmp, "pred.png")) > 0
        f1.clf(); f2.clf()

        # metrics
        t = torch.randn(4, 3, 16, 16) + 2
        assert torch.allclose(relative_l2(t, t), torch.zeros(3))
        assert relative_l2(torch.zeros_like(t), t).allclose(torch.ones(3))
        mask = torch.zeros(4, 16, 16, dtype=torch.bool)
        mask[:, :8] = True
        p = t.clone(); p[:, :, 8:] += 100          # error only outside mask
        assert torch.allclose(relative_l2(p, t, mask), torch.zeros(3), atol=1e-6)
        assert relative_l2(p, t).min() > 0.1
        rep = per_channel_report(pred, y)
        assert set(rep) == {"pressure", "ux", "uy", "mean"}

        # safe extraction rejects paths that escape
        import io, tarfile
        bad = os.path.join(tmp, "bad.tar.gz")
        with tarfile.open(bad, "w:gz") as tf:
            info = tarfile.TarInfo("../evil.txt"); info.size = 1
            tf.addfile(info, io.BytesIO(b"x"))
        try:
            safe_extract(bad, os.path.join(tmp, "out"))
            raise AssertionError("unsafe tar was accepted")
        except RuntimeError:
            pass
    print("OK")


if __name__ == "__main__":
    main()
