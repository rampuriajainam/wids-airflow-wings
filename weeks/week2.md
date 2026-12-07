# Week 2: A plain CNN

Goal: train your first real model and beat the baseline.

## Watch

- [StatQuest: Backpropagation Main Ideas](https://www.youtube.com/watch?v=IN2XmBhILt4)
- [StatQuest: Image Classification with Convolutional Neural Networks](https://www.youtube.com/watch?v=HGwBXDKFk9I)

Optional:
- [StatQuest: Gradient Descent, Step-by-Step](https://www.youtube.com/watch?v=sDv4f4s2SB8)
- [IBM Technology: What are Convolutional Neural Networks?](https://www.youtube.com/watch?v=QzY57FaENXg)

## Tasks

1. Build a CNN that takes the 3 input channels (3 by 128 by 128) and outputs the 3 flow channels (3 by 128 by 128): an encoder that shrinks the image and a decoder that grows it back.
2. Write your own training loop: forward pass, loss, backward pass, optimiser step, validation each epoch.
3. First overfit one batch of 8 samples until the loss is almost zero. If it cannot, there is a bug. Then train on everything.
4. Plot training and validation loss.
5. Compare the validation error with your week 1 baseline.
6. Plot prediction vs truth vs error for 3 samples (the helper plot does this).

## Deliverable

- Loss curves, your error vs the baseline, 3 prediction plots
- Where is the error largest? (look near the wing)
- What broke this week and how you found it

## Stuck?

Post in the group chat: what you expected, what happened, and the smallest code that shows it.
