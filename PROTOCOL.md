# Study protocol

Everyone in this project follows the same settings, so that all results can be put in one table and compared fairly. Together, the group's results form a small study: which models generalise to wing shapes they never saw?

If you break a rule on purpose (for an experiment), say so clearly next to that result. It will be reported separately.

## Fixed for everyone

**Data**
- Dataset: Deep Flow Prediction, reduced set (6.4k training samples), loaded with `utils/airfoil_data.py`
- Validation split: `get_loaders(..., val_fraction=0.1, seed=0)`. Do not change these.
- Test set: the provided test set (wing shapes not in training)
- Normalisation: the helper's, unchanged
- Input: the 3 given channels (free-stream x, free-stream y, mask), 3 by 128 by 128
- Output: pressure, velocity x, velocity y, 3 by 128 by 128

**Training**
- The same settings for every model: Adam, learning rate 1e-3 with cosine decay to 1e-5, batch size 32, L1 loss on fluid pixels only
- The same time budget for every run on a single Kaggle T4: `BUDGET_MINUTES` in the notebooks
- For your week 4 model, keep these settings unless changing them is the point of your experiment. Then say so in `notes`
- Pick your final checkpoint using the validation set only

**The test set**
- Do not look at test-set error until week 5
- Never tune anything on the test set

**Evaluation**
- Metric: relative L2 error per channel from `utils/metrics.py`, on denormalised fields, fluid region only (airfoil pixels excluded)
- Report validation and test error
- 3 training seeds for every model in your final table (seeds 0, 1, 2). Report the mean and the spread.

## What to report for each run

One row per model per seed, in a CSV file named `results/<your-name>.csv` with these columns:

```
name, model, params, seed, train_minutes, val_p, val_ux, val_uy, test_p, test_ux, test_uy, test64_p, test64_ux, test64_uy, inference_ms, notes
```

- `params`: number of trainable parameters
- `test64_*`: error on inputs downsampled to 64 by 64 (week 5); leave empty if the model cannot run on them, and say why in `notes`
- `inference_ms`: time for one forward pass of a single sample on the T4
- `notes`: loss, optimiser, learning rate, batch size, epochs, anything unusual

Add your CSV to the `results` folder by pull request at the end of week 5.

## Required models in everyone's table

Baseline (mean field), CNN, U-Net, FNO, and your own week 4 model.
