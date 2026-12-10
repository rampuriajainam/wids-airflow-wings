# Predicting Airflow Around Aircraft Wings with Machine Learning

WiDS 6.0, Analytics Club, IIT Bombay. A 5-week project.

We train models that take a wing (airfoil) shape and predict the airflow around it: pressure and the two velocity components. We start with a simple baseline, then a CNN and a U-Net, then a Fourier Neural Operator (FNO), and then a model each of us picks. In the last week we test whether the models still work on wing shapes they never saw in training.

Time: about 6 to 8 hours a week for the main tasks, plus optional extras. Compute: a free Kaggle account (T4 GPU) is enough.

## The 5 weeks

| Week | Topic | End result |
|---|---|---|
| 1 | Setup, the data, a baseline | Plots of the data and a baseline error number |
| 2 | CNN and U-Net | Both models, and what skip connections change |
| 3 | Fourier Neural Operator | An FNO compared with the CNN and U-Net |
| 4 | Your own model | A model you chose, tested against the others |
| 5 | Unseen wings, comparison, report | A short report comparing all models |

Details: [week 1](weeks/week1.ipynb), [week 2](weeks/week2.md), [week 3](weeks/week3.md), [week 4](weeks/week4.md), [week 5](weeks/week5.md). Code for each week is added as the week starts.

Midterm submission at the end of week 3: one file with your results so far, a few plots, a progress note and your week 4 model choice. Details in [week 3](weeks/week3.md).

## Getting started

1. Fork this repo (Fork button, top right). Your work goes in your fork.
2. Make a Kaggle account and verify your phone number (needed for the GPU and internet).
3. Create a Kaggle notebook. Settings: Accelerator to GPU T4, Internet on.
4. Week 1 is a notebook: [weeks/week1.ipynb](weeks/week1.ipynb). Open it in Kaggle (File, Import Notebook, paste the GitHub link to the file), or copy its cells into a new notebook. Its setup cell clones your fork and downloads the data. Videos and tasks are inside it.
5. Every week, download your notebook from Kaggle and upload it to your fork as `notebooks/weekN.ipynb` (on GitHub: Add file, Upload files).

## Notes

Keep notes through the project in whatever form you like: a doc, a notebook, or pen and paper. They are for you, so you can come back later and remember what you built and why. A [suggested template](templates/learning_doc.md) is there if you want one.

## Study protocol

Everyone uses the same data split, metric and training budget, so all results can go into one shared table and together make a small study. See [the protocol](PROTOCOL.md) before week 2.

## Good to know

- Basic Python is enough to start. Week 1 has a short catch-up list for NumPy and PyTorch.
- Helper code for loading data, plotting and error metrics is in [utils](utils). The models and training loops are yours to write.
- Each week lists its videos and optional papers.
- Report real numbers, including bad ones. A model that does not generalise is still a result.

## Dataset

Deep Flow Prediction dataset (Thuerey et al.): airfoil flow computed with a standard CFD solver (RANS), already on 128 by 128 grids. Each sample has 3 input channels (free-stream velocity x, free-stream velocity y, airfoil mask) and 3 output channels (pressure, velocity x, velocity y). Source: [Deep-Flow-Prediction repository](https://github.com/thunil/Deep-Flow-Prediction) (reduced 6.4k sample set, 1.2 GB).
