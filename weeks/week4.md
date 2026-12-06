# Week 4: Fourier Neural Operator (FNO)

Goal: train an FNO on the same data and understand how it differs from a CNN.

## Concepts

- [Steve Brunton: The Fourier Transform](https://www.youtube.com/watch?v=jVYs-GTqm5U)
- [Steve Brunton: The Discrete Fourier Transform (DFT)](https://www.youtube.com/watch?v=nl9TZanwbBk)
- [Steve Brunton: Fourier Neural Operator (FNO)](https://www.youtube.com/watch?v=W8PybqAk6Ik)
- [Yannic Kilcher: Fourier Neural Operator paper explained](https://www.youtube.com/watch?v=IaS72aHrJKE)
- [Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895) (optional paper)
- [Fourier Neural Operators Explained: A Practical Perspective](https://arxiv.org/abs/2512.01421) (optional, readable)

Short version: a CNN looks at small patches. An FNO transforms the field to frequencies, mixes a limited number of low frequencies with learned weights, then transforms back, so every layer sees the whole domain at once.

## Library

We use the [neuraloperator library](https://github.com/neuraloperator/neuraloperator) ([docs](https://neuraloperator.github.io/dev/index.html)). Install with `pip install neuraloperator` (on Kaggle, turn internet on).

## Tasks

1. Read the library quickstart and run the FNO on a tiny example so you know the arguments: `n_modes`, `hidden_channels`, `in_channels`, `out_channels`.
2. Train an FNO on our data with the same split and metric as before. Your own training loop is preferred. The library trainer is allowed, but then explain what it does.
3. The FFT assumes the field repeats at the edges. Our wing flow does not. Try padding the field and note whether it changes the error.
4. Ablation: train with n_modes of 8, 16 and 32. Plot error against modes. Why would too few modes hurt near the wing?
5. Add FNO to your comparison table next to the CNN and U-Net.
6. Plot prediction vs truth vs error for the same 3 samples.

## Deliverable

- Table with 4 or more models: CNN, U-Net, U-Net no skips, FNO (and modes variants)
- A plot of error vs number of modes
- One paragraph: in your own words, why does the FFT need a regular grid, and why is a wing a problem for that?

## Optional stretch

- Write your own spectral convolution layer instead of using the library layer
- Read [Geo-FNO](https://arxiv.org/abs/2207.05209), which handles irregular geometries
