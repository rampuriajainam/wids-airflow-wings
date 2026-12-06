# Week 1: Setup, the data, a baseline

Goal: get the data loaded, understand every channel, and set a baseline error that all later models must beat.

## Step 0: Catch-up pack (skip if you are comfortable)

Do only what you need. Total at most 2 hours.

- Python: [Kaggle Learn: Python](https://www.kaggle.com/learn/python)
- NumPy: [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html)
- Plotting: [Matplotlib quick start](https://matplotlib.org/stable/users/explain/quick_start.html)
- Tensors: [StatQuest: Tensors for Neural Networks, Clearly Explained](https://www.youtube.com/watch?v=L35fFDpwIM4)
- PyTorch: [StatQuest: The StatQuest Introduction to PyTorch](https://www.youtube.com/watch?v=FHdlXe1bSe4)
- PyTorch basics (official): [Learn the Basics](https://pytorch.org/tutorials/beginner/basics/intro.html)

Small check: if you can make a 128 by 128 NumPy array, plot it with a colourbar, and turn it into a PyTorch tensor, you are ready.

## Step 1: Concepts (watch before coding)

- [StatQuest: The Essential Main Ideas of Neural Networks](https://www.youtube.com/watch?v=CqOfi41LfDw)
- [StatQuest: Machine Learning Fundamentals: Cross Validation](https://www.youtube.com/watch?v=fSytzGwwBVw) (why we split data into train, validation and test)
- [StatQuest: Machine Learning Fundamentals: Bias and Variance](https://www.youtube.com/watch?v=EuBBz3bI-aA)

## Step 2: Tasks

1. Set up a Kaggle notebook with the T4 GPU on. Check that `torch.cuda.is_available()` is True.
2. Download the dataset with the helper script in utils and load it with the helper loader.
3. Plot at least 5 samples: the three input channels and the three output channels. Write down in your learning doc what each channel means and what you notice (where is pressure highest, where does the air slow down).
4. Find the range of each channel. Why do we normalise before training?
5. Baseline: predict the average training output field for every test input. Compute the relative L2 error with the helper metric. This number is your floor. Every model you build must beat it.
6. Write a short note: what does it mean for a model to "generalise", and why do we keep a test set of wings the model never saw?

## Deliverable (put it in your learning doc)

- 5 sample plots with captions
- Your baseline error per channel
- At least 2 questions you still have

## Optional

Plot how pressure changes along a horizontal line through the wing for 3 different wings.
