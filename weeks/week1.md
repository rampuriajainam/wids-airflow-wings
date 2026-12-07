# Week 1: Setup, the data, a baseline

Goal: get the data loaded, understand every channel, and set a baseline error that all later models must beat.

## Catch-up (only if you need it)

- [Kaggle Learn: Python](https://www.kaggle.com/learn/python)
- [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html)
- [StatQuest: The StatQuest Introduction to PyTorch](https://www.youtube.com/watch?v=FHdlXe1bSe4)

If you can make a 128 by 128 NumPy array, plot it with a colourbar, and turn it into a PyTorch tensor, skip this.

## Watch

- [StatQuest: The Essential Main Ideas of Neural Networks](https://www.youtube.com/watch?v=CqOfi41LfDw)

Optional:
- [StatQuest: Cross Validation](https://www.youtube.com/watch?v=fSytzGwwBVw) (why we split data into train, validation and test)

## Tasks

1. Set up a Kaggle notebook with the T4 GPU on. Check that `torch.cuda.is_available()` is True.
2. Download the dataset with the helper script in utils and load it with the helper loader.
3. Plot 5 samples: the 3 input channels and the 3 output channels. In your learning doc, write what each channel means and what you notice (where is pressure highest, where does the air slow down).
4. Baseline: predict the average training output field for every input. Compute the relative L2 error with the helper metric. Every model you build must beat this number.

## Deliverable (in your learning doc)

- 5 sample plots with captions
- Your baseline error per channel
- At least 2 questions you still have
