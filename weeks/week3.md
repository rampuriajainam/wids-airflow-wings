# Week 3: Fourier Neural Operator (FNO)

Goal: train an FNO on the same data and compare it with your CNN and U-Net.

Follow the [study protocol](../PROTOCOL.md): same split, metric, training settings and time budget as everyone else.

## Watch

- [Steve Brunton: The Fourier Transform](https://www.youtube.com/watch?v=jVYs-GTqm5U)
- [3Blue1Brown: But what is the Fourier Transform?](https://www.youtube.com/watch?v=spUNpyF58BY)
- [Steve Brunton: The Discrete Fourier Transform (DFT)](https://www.youtube.com/watch?v=nl9TZanwbBk)
- [Steve Brunton: Fourier Neural Operator (FNO)](https://www.youtube.com/watch?v=W8PybqAk6Ik)
- [Yannic Kilcher: Fourier Neural Operator paper explained](https://www.youtube.com/watch?v=IaS72aHrJKE)

Optional:
- [Fourier Neural Operator for Parametric PDEs](https://arxiv.org/abs/2010.08895) (the original paper)
- [Fourier Neural Operators Explained: A Practical Perspective](https://arxiv.org/abs/2512.01421) (paper, friendlier than the original)
- [neuraloperator docs](https://neuraloperator.github.io/dev/index.html)

The idea in one line: a CNN layer looks at a small patch; an FNO layer converts the whole field into frequencies, keeps only the low ones, multiplies them by learned weights and converts back, so each layer sees the whole field at once.

## Library

Use the [neuraloperator library](https://github.com/neuraloperator/neuraloperator) (`pip install neuraloperator`, turn internet on in Kaggle). You do not write the FNO layers yourself.

## Tasks

1. Run the library quickstart on a tiny example so you know the main arguments: `n_modes`, `hidden_channels`, `in_channels`, `out_channels`.
2. Train an FNO on our data with your own training loop, same split and metric as before.
3. Train it with 8, 16 and 32 modes. Plot error against modes. Why would too few modes hurt near the wing?
4. The Fourier transform assumes the field wraps around at the edges; our flow does not. Pad the field before the FNO and see whether the error changes.
5. Add the FNO to your comparison table.
6. Plot prediction vs truth vs error for the same 3 samples.

## Deliverable

- Updated table: baseline, CNN, U-Net, FNO (each modes setting, with and without padding)
- A plot of error vs number of modes
- In your own words: how is an FNO layer different from a convolution layer?

## Submit
- Upload your notebook to your fork as `notebooks/week3.ipynb` (download it from Kaggle, then on GitHub: Add file, Upload files)

## Midterm submission (end of week 3)

Deadline: end of week 3, exact date announced in the group

One file in your fork, `midterm.pdf` or `midterm.md`, with:

1. A results table: baseline, CNN, U-Net and FNO, validation error per channel (pressure, velocity x, velocity y). No test-set numbers yet.
2. Some pictures: prediction vs truth vs error for 2 or 3 samples, for your best model at least.
3. A short progress note: what you have done, what is not working, what you still do not understand.
4. Your week 4 model: which one you picked from [week 4](week4.md) (or your own idea), why you think it might do well, and roughly how you will build it.

## Optional

- Write your own spectral convolution layer instead of using the library one, and check it matches
- Read [Geo-FNO](https://arxiv.org/abs/2207.05209), an FNO for irregular shapes like real wing meshes
