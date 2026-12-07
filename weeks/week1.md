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
- [StatQuest: Bias and Variance](https://www.youtube.com/watch?v=EuBBz3bI-aA)
- [StatQuest: Tensors for Neural Networks](https://www.youtube.com/watch?v=L35fFDpwIM4)
- [3Blue1Brown: But what is a neural network?](https://www.youtube.com/watch?v=aircAruvnKk)
- [Steve Brunton: A Neural Network Primer](https://www.youtube.com/watch?v=_56bfCu02ZE)
- [Steve Brunton: Physics Informed Machine Learning, high-level overview](https://www.youtube.com/watch?v=JoFW2uSd3Uo) (why ML for physics at all)
- [Matplotlib quick start](https://matplotlib.org/stable/users/explain/quick_start.html), [PyTorch: Learn the Basics](https://pytorch.org/tutorials/beginner/basics/intro.html)
- [Kaggle: using GPUs efficiently](https://www.kaggle.com/docs/efficient-gpu-usage)

## Tasks

1. Set up a Kaggle notebook with the T4 GPU on. Check that `torch.cuda.is_available()` is True.
2. Download the dataset with the helper script in utils and load it with the helper loader.
3. Plot 5 samples: the 3 input channels and the 3 output channels. In your notes, write what each channel means and what you notice (where is pressure highest, where does the air slow down).
4. Baseline: predict the average training output field for every input. Compute the relative L2 error with the helper metric. Every model you build must beat this number.
5. Find the minimum, maximum, mean and standard deviation of each channel. Write one line on why we normalise before training.
6. Plot the pressure along a horizontal line through the wing for 3 different wings. How does it change with the wing shape?

## Deliverable (in your notes)

- 5 sample plots with captions
- Your baseline error per channel
- At least 2 questions you still have
