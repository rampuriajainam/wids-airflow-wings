"""Simple plots for airfoil samples and model predictions."""
import matplotlib.pyplot as plt
import numpy as np

NAMES = ("pressure", "ux", "uy")


def _np(x):
    """Convert a torch tensor or array to a numpy array."""
    if hasattr(x, "detach"):
        x = x.detach().cpu().numpy()
    return np.asarray(x)


def _outline(ax, mask):
    """Draw the airfoil outline as a contour of the mask channel (mid-level)."""
    mask = _np(mask)
    if mask.max() > mask.min():
        ax.contour(mask, levels=[(mask.max() + mask.min()) / 2], colors="k", linewidths=1)


def _finish(fig, save_path):
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=120)
    return fig


def plot_sample(inputs, targets, names=NAMES, save_path=None):
    """Show the 3 target fields with colorbars; inputs[2] is the mask outline."""
    inputs, targets = _np(inputs), _np(targets)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    for k, ax in enumerate(axes):
        im = ax.imshow(targets[k].T, origin="lower", cmap="viridis")  # x horizontal
        _outline(ax, inputs[2].T)
        ax.set_title(names[k])
        fig.colorbar(im, ax=ax, fraction=0.046)
    return _finish(fig, save_path)


def plot_prediction(target, pred, names=NAMES, save_path=None):
    """Rows = fields, columns = truth / prediction / absolute error.
    Truth and prediction share one colour scale per row."""
    target, pred = _np(target), _np(pred)
    fig, axes = plt.subplots(3, 3, figsize=(12, 10))
    for r in range(3):
        err = np.abs(pred[r] - target[r])
        vmin = min(target[r].min(), pred[r].min())
        vmax = max(target[r].max(), pred[r].max())
        panels = [(target[r], "truth", vmin, vmax, "viridis"),
                  (pred[r], "prediction", vmin, vmax, "viridis"),
                  (err, "abs error", 0, err.max(), "magma")]
        for c, (img, title, lo, hi, cmap) in enumerate(panels):
            ax = axes[r, c]
            im = ax.imshow(img.T, origin="lower", cmap=cmap, vmin=lo, vmax=hi)
            ax.set_title(f"{names[r]}: {title}")
            fig.colorbar(im, ax=ax, fraction=0.046)
    return _finish(fig, save_path)
