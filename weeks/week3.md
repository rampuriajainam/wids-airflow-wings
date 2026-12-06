# Week 3: U-Net

Goal: build a U-Net and find out why skip connections help.

## Concepts

- [rupert ai: The U-Net explained in 10 minutes](https://www.youtube.com/watch?v=NhdzGfB1q74)
- [U-Net: Convolutional Networks for Biomedical Image Segmentation](https://arxiv.org/abs/1505.04597) (optional paper; read the architecture figure first)
- The same idea applied to airflow: [Deep Learning Methods for RANS Simulations of Airfoil Flows](https://arxiv.org/abs/1810.08217) (optional paper; this is where our dataset comes from)
- Revisit [StatQuest: Bias and Variance](https://www.youtube.com/watch?v=EuBBz3bI-aA) when you look at overfitting

## Tasks

1. Build a U-Net: an encoder that downsamples, a decoder that upsamples, and skip connections that copy encoder features to the decoder at the same size.
2. Train it with the same data, loss and settings as your week 2 CNN, so the comparison is fair.
3. Ablation: remove the skip connections (everything else the same) and train again. Compare the three models: CNN, U-Net, U-Net without skips.
4. Plot prediction vs truth vs error for the same 3 samples you used last week.
5. Look at the error close to the wing surface and in the wake behind the wing. Which model does better where?
6. Count the parameters of each model (one line of code). Is the bigger model better?

## Deliverable

- A table: model, parameters, validation relative L2 per channel
- Prediction plots
- Two or three sentences on what the skip connections actually do, in your own words

## Optional

Try a different loss (for example weighting the error near the wing more) and see if it helps.
