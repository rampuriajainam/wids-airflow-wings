# Week 3: Fourier Neural Operator (FNO)

Goal: train an FNO on the same data and compare it with your CNN and U-Net.

## Watch

- [Steve Brunton: The Fourier Transform](https://www.youtube.com/watch?v=jVYs-GTqm5U)
- [Steve Brunton: Fourier Neural Operator (FNO)](https://www.youtube.com/watch?v=W8PybqAk6Ik)

Optional:
- [Fourier Neural Operator for Parametric PDEs](https://arxiv.org/abs/2010.08895) (the original paper)

The idea in one line: a CNN layer looks at a small patch; an FNO layer converts the whole field into frequencies, keeps only the low ones, multiplies them by learned weights and converts back, so each layer sees the whole field at once.

## Library

Use the [neuraloperator library](https://github.com/neuraloperator/neuraloperator) (`pip install neuraloperator`, turn internet on in Kaggle). You do not write the FNO layers yourself.

## Tasks

1. Run the library quickstart on a tiny example so you know the main arguments: `n_modes`, `hidden_channels`, `in_channels`, `out_channels`.
2. Train an FNO on our data with your own training loop, same split and metric as before.
3. Train it twice: with 8 modes and with 16 modes. Which is better?
4. Add the FNO to your comparison table.
5. Plot prediction vs truth vs error for the same 3 samples.

## Deliverable

- Updated table: baseline, CNN, U-Net, FNO
- In your own words: how is an FNO layer different from a convolution layer?

## Also this week: pick your week 4 model

Read [week 4](week4.md) and choose a model. Bring your choice (one paragraph) to the meeting.

## Optional

- Try more modes (32) and plot error vs modes
- Pad the field before the FNO (the Fourier transform assumes the field wraps around at the edges) and see if the error changes
