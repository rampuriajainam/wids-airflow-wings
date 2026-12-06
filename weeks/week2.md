# Week 2: A plain CNN

Goal: train your first real model and beat the baseline.

## Concepts

- Training basics: [StatQuest: Neural Networks Pt. 2: Backpropagation Main Ideas](https://www.youtube.com/watch?v=IN2XmBhILt4)
- [StatQuest: Gradient Descent, Step-by-Step](https://www.youtube.com/watch?v=sDv4f4s2SB8)
- [StatQuest: Neural Networks Part 8: Image Classification with Convolutional Neural Networks (CNNs)](https://www.youtube.com/watch?v=HGwBXDKFk9I)
- [StatQuest: Neural Networks Pt. 3: ReLU In Action](https://www.youtube.com/watch?v=68BZ5f7P94E)
- [IBM Technology: What are Convolutional Neural Networks (CNNs)?](https://www.youtube.com/watch?v=QzY57FaENXg)
- [3Blue1Brown: But what is a convolution?](https://www.youtube.com/watch?v=KuXjwB4LzSA)
- [Steve Brunton: Neural Network Architectures and Deep Learning](https://www.youtube.com/watch?v=oJNHXPs0XDk)
- Coding it: [StatQuest: Introduction to Coding Neural Networks with PyTorch and Lightning](https://www.youtube.com/watch?v=khMzi6xPbuM) (we use plain PyTorch, but the ideas are the same)

## Tasks

1. Build a CNN that takes the 3 input channels (3 by 128 by 128) and outputs the 3 flow channels (3 by 128 by 128). Start with an encoder (convolutions that shrink the image) and a decoder (that grows it back).
2. Write your own training loop: forward pass, loss, backward pass, optimiser step, validation each epoch.
3. First overfit a single batch of 8 samples until the loss is almost zero. If it cannot, there is a bug. Only then train on everything.
4. Choose a loss (L1 or MSE) and write one sentence on why.
5. Log training and validation loss and plot both. Is the model overfitting?
6. Evaluate on the validation set with the relative L2 metric and compare against your week 1 baseline.
7. Plot prediction vs truth vs error for 3 samples.

## Deliverable

- Loss curves, a before and after comparison with the baseline, 3 prediction plots
- One paragraph: where is the error largest, and why do you think so (look near the wing surface)?
- What broke this week and how you found it

## Stuck?

Post in the group chat with: what you expected, what happened, and the smallest code that shows it.
