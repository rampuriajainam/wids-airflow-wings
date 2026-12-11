# Week 2: CNN and U-Net

Goal: train a plain CNN, turn it into a U-Net by adding skip connections, and see what changes.

Follow the [study protocol](../PROTOCOL.md): same split, metric, training settings and time budget as everyone else.

## Watch

- [StatQuest: Backpropagation Main Ideas](https://www.youtube.com/watch?v=IN2XmBhILt4)
- [StatQuest: Image Classification with Convolutional Neural Networks](https://www.youtube.com/watch?v=HGwBXDKFk9I)
- [The U-Net explained in 10 minutes](https://www.youtube.com/watch?v=NhdzGfB1q74)
- [StatQuest: Gradient Descent, Step-by-Step](https://www.youtube.com/watch?v=sDv4f4s2SB8)
- [3Blue1Brown: But what is a convolution?](https://www.youtube.com/watch?v=KuXjwB4LzSA)
- [IBM Technology: What are Convolutional Neural Networks?](https://www.youtube.com/watch?v=QzY57FaENXg)

Optional:
- [Deep Learning Methods for RANS Simulations of Airfoil Flows](https://arxiv.org/abs/1810.08217) (paper; a U-Net on exactly our dataset)
- [StatQuest: Backpropagation Details Pt. 1](https://www.youtube.com/watch?v=iyn2zdALii8)
- [StatQuest: ReLU In Action](https://www.youtube.com/watch?v=68BZ5f7P94E)
- [StatQuest: Introduction to Coding Neural Networks with PyTorch and Lightning](https://www.youtube.com/watch?v=khMzi6xPbuM)
- [Steve Brunton: Neural Network Architectures and Deep Learning](https://www.youtube.com/watch?v=oJNHXPs0XDk)
- [U-Net: Convolutional Networks for Biomedical Image Segmentation](https://arxiv.org/abs/1505.04597) (the original U-Net paper)

## Part A: CNN

1. Build a CNN that takes the 3 input channels (3 by 128 by 128) and outputs the 3 flow channels (3 by 128 by 128): an encoder that shrinks the image and a decoder that grows it back.
2. Write your own training loop: forward pass, loss, backward pass, optimiser step, validation each epoch.
3. First overfit one batch of 8 samples until the loss is almost zero. If it cannot, there is a bug. Then train on everything.
4. Plot training and validation loss, and compare the validation error with your week 1 baseline.
5. Train once with L1 loss and once with MSE loss. Which gives the lower error, and on which channel?

## Part B: U-Net

6. Add skip connections that copy encoder features to the decoder at the same size. That is a U-Net.
7. Train it with exactly the same data, loss and settings as the CNN, so the comparison is fair.
8. Then remove the skips again from the U-Net (keep everything else) to check that the skips are what made the difference.
9. Plot prediction vs truth vs error for the same 3 samples for both models (the helper plot does this).

## Deliverable

- A table: model, number of parameters, validation error per channel (baseline, CNN with L1 and MSE, U-Net, U-Net without skips)
- Loss curves and prediction plots
- Two or three sentences, in your own words: what do the skip connections do, and where is the error largest (look near the wing)?

## Submit
- Upload your notebook to your fork as `notebooks/week2.ipynb` (download it from Kaggle, then on GitHub: Add file, Upload files)

## Stuck?

Ask in the group: what you expected, what happened, and the smallest code that shows it.
