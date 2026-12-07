# Week 3: U-Net

Goal: build a U-Net and see why skip connections help.

## Watch

- [The U-Net explained in 10 minutes](https://www.youtube.com/watch?v=NhdzGfB1q74)

Optional:
- [Deep Learning Methods for RANS Simulations of Airfoil Flows](https://arxiv.org/abs/1810.08217) (paper; a U-Net on exactly our dataset)

## Tasks

1. Build a U-Net: your week 2 encoder and decoder, plus skip connections that copy encoder features to the decoder at the same size.
2. Train it with the same data, loss and settings as your CNN, so the comparison is fair.
3. Remove the skip connections (everything else the same) and train again.
4. Compare the three: CNN, U-Net, U-Net without skips. Count the parameters of each.
5. Plot prediction vs truth vs error for the same 3 samples as last week.

## Deliverable

- A table: model, parameters, validation error per channel
- Prediction plots
- Two or three sentences, in your own words, on what the skip connections do
