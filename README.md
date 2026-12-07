# Predicting Airflow Around Aircraft Wings with Machine Learning

WiDS 6.0, Analytics Club, IIT Bombay. A 5-week guided project.

You will train models that take a wing (airfoil) shape and predict the airflow around it: pressure and the two velocity components. You start with a simple baseline, build a CNN and a U-Net, then a Fourier Neural Operator (FNO), and then a model of your own choice. In the last week you test whether your models still work on wing shapes they never saw in training.

Time: about 6 to 8 hours a week for the main tasks. The optional parts can take as much more as you like. Compute: a free Kaggle account (T4 GPU) is enough.

## How the 5 weeks go

| Week | Topic | You finish with |
|---|---|---|
| 1 | Setup, the data, a baseline | Plots of the data and a baseline error number |
| 2 | CNN and U-Net | Both models, and what skip connections change |
| 3 | Fourier Neural Operator | An FNO compared with your CNN and U-Net |
| 4 | Your own model | A model you chose, tested against the others |
| 5 | Unseen wings, comparison, report | A 2-page report comparing all models |

Details for each week are in the weeks folder: [week 1](weeks/week1.md), [week 2](weeks/week2.md), [week 3](weeks/week3.md), [week 4](weeks/week4.md), [week 5](weeks/week5.md).

## Your notes (important)

Keep a running set of notes through the project, in whatever form you like: a doc, a notebook, or pen and paper. They are for you, so that months later you can come back and remember what you built and why.

A [suggested template](templates/learning_doc.md) is there if you want a structure. You do not have to use it. Good notes usually have, each week:

- What I did
- What broke, and how I fixed it
- What I still do not understand
- My plots and numbers

Bring them to the weekly meeting; that is what we talk about. You should be able to explain every line of your model and training loop in your own words.

## Weekly rhythm

- One group meeting a week. Bring your notes.
- Questions go in the group chat, not in DMs, so everyone sees the answer.
- From 15 December to 3 January the mentor is away. Those weeks are self-paced: resources and deadlines are written in advance, and questions go in the group chat.

## Study protocol

All of us use the same data split, metric and training budget, so everyone's results go into one shared table and together form a small study. Read [the protocol](PROTOCOL.md) before week 2.

## Ground rules

- Basic Python is enough to start. If you are new to NumPy or PyTorch, do the catch-up list in [week 1](weeks/week1.md).
- If you are already comfortable, skip the catch-up and go straight to the data.
- Papers are optional. Reading them is good, and it is also fun. See [papers](resources/papers.md).
- Report real numbers, including bad ones. A model that does not generalise is a result, not a failure.

## Setup

1. Make a Kaggle account and turn on the T4 GPU in a notebook (Settings, Accelerator). You get about 30 free GPU hours a week.
2. Install what you need locally if you also want to work offline: `pip install -r requirements.txt`.
3. Helper code for loading the data, plotting and error metrics is in the utils folder. You write the models and the training loop yourself.

## Dataset

Deep Flow Prediction dataset (Thuerey et al.): airfoil flow computed with a standard CFD solver (RANS), already on 128 by 128 grids. Each sample has 3 input channels (free-stream velocity x, free-stream velocity y, airfoil mask) and 3 output channels (pressure, velocity x, velocity y). Download page: [Deep-Flow-Prediction repository](https://github.com/thunil/Deep-Flow-Prediction) (use the reduced 6.4k sample set, 1.2 GB).

## More

All videos, tutorials and papers: [resources](resources/resources.md) and [papers](resources/papers.md).
