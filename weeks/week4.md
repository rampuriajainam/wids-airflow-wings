# Week 4: Your own model

Goal: this field is new and moving fast. This week you pick a model yourself and find out whether it beats the U-Net and the FNO.

Follow the [study protocol](../PROTOCOL.md): same split, metric and 1-hour training budget as everyone else.

## Rules (so everyone's results can be compared)

- Everything in the [study protocol](../PROTOCOL.md): same data, split, metric and 1-hour T4 budget
- Write a one-paragraph proposal before week 4 starts: which model, why you think it might do well, and roughly how you will build it

## Watch

- [Steve Brunton: Physics Informed Machine Learning, high-level overview](https://www.youtube.com/watch?v=JoFW2uSd3Uo)
- [Steve Brunton: Deep Operator Networks (DeepONet)](https://www.youtube.com/watch?v=CDCyOHXDRcI)
- [BYU FLOW Lab: Neural Operators, FNO and DeepONet](https://www.youtube.com/watch?v=COEItKEZ-is)

Plus the video or paper for the model you pick (linked in the table below).

## Suggested models

Pick one of these, or propose your own.

| Model | Difficulty | Where to start |
|---|---|---|
| Tensorized FNO (TFNO) | Easy | Already in the neuraloperator library (`TFNO`); a lighter FNO |
| U-shaped neural operator (UNO) | Easy to medium | In the library (`UNO`); a U-Net made of FNO layers. [Paper](https://arxiv.org/abs/2204.11127) |
| U-Net with a better loss | Easy to medium | Weight the error near the wing more, or add a simple physics term |
| Attention U-Net | Medium | Your week 2 U-Net plus attention gates on the skips. [Paper](https://arxiv.org/abs/1804.03999) |
| DeepONet | Medium | Write it yourself. [Steve Brunton: DeepONet](https://www.youtube.com/watch?v=CDCyOHXDRcI), [paper](https://arxiv.org/abs/1910.03193) |
| Small vision transformer | Hard | Cut the field into patches and use transformer layers. [StatQuest: Transformer Neural Networks](https://www.youtube.com/watch?v=zxQyTK8quyY), [ViT paper](https://arxiv.org/abs/2010.11929) |
| Your own idea | Any | Anything you found in a paper or video, if it fits the rules |

If you are short on time this week, TFNO or the better-loss U-Net are fine choices.

Optional background:
- [Steve Brunton: Physics Informed Neural Networks](https://www.youtube.com/watch?v=-zrY7P2dVC4) (for the physics-loss idea)
- [AirfRANS](https://github.com/Extrality/AirfRANS) ([paper](https://arxiv.org/abs/2212.07564)): a larger, harder airfoil dataset on irregular meshes, if you want a real challenge

## Tasks

1. Build and train your model.
2. Add it to the comparison table.
3. Plot prediction vs truth vs error for the same 3 samples.
4. Change one thing in your model (size, a layer, the loss) and train again, so you know which part matters.

## Deliverable

- Updated table with your model
- In your own words: how does your model work, and did it beat the U-Net and FNO? If not, your best guess why.
- Upload your notebook to your fork as `notebooks/week4.ipynb` (download it from Kaggle, then on GitHub: Add file, Upload files)
