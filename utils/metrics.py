"""Error metrics for flow-field predictions."""
import torch


def relative_l2(pred, target, mask=None):
    """Per-channel relative L2 error, averaged over the batch.

    pred, target: tensors [B, C, H, W].
    mask: optional BOOLEAN tensor, True = fluid pixel to INCLUDE in the error
          (so solid/airfoil pixels should be False). Shape [B,H,W], [B,1,H,W]
          or [H,W]. The caller must build it (and convert with `.bool()`);
          this function does not guess which mask value means fluid.
    Returns a tensor of shape [C]:  mean_b ||pred-target||_2 / ||target||_2.
    """
    if pred.dim() == 3:                      # single sample [C,H,W] -> [1,C,H,W]
        pred, target = pred.unsqueeze(0), target.unsqueeze(0)
    diff = pred - target
    if mask is not None:
        m = mask.to(torch.bool)
        while m.dim() < pred.dim():          # broadcast to [B,C,H,W]
            m = m.unsqueeze(-3) if m.dim() == 3 else m.unsqueeze(0)
        diff = diff * m
        target = target * m
    num = diff.pow(2).sum(dim=(-2, -1)).sqrt()      # [B, C]
    den = target.pow(2).sum(dim=(-2, -1)).sqrt()    # [B, C]
    return (num / (den + 1e-12)).mean(dim=0)


def per_channel_report(pred, target, mask=None, names=("pressure", "ux", "uy")):
    """Return {name: relative L2} for each channel plus 'mean'."""
    err = relative_l2(pred, target, mask)
    out = {n: float(e) for n, e in zip(names, err)}
    out["mean"] = float(err.mean())
    return out
