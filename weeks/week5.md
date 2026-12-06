# Week 5: Unseen wings, comparison, report

Goal: find out which model generalises best and write it up honestly.

## Tasks

1. Evaluate every model on the held-out test set: wing shapes never seen in training. Report relative L2 per channel (pressure, velocity x, velocity y).
2. Compare validation error (seen-type wings) with test error. Which model drops the most? That is the generalisation gap.
3. Find the 3 worst test predictions for your best model. Plot them. What is special about those wings or flow conditions?
4. Resolution test (FNO claim): downsample the inputs to 64 by 64 and see how each model copes. The FNO is supposed to be less tied to the grid. Does your result agree? A CNN or U-Net may need resizing; say what you did.
5. Speed: time one forward pass on the GPU for each model. Compare with the "hours of CFD" in the project description.
6. Write the report (below).

## Report (2 pages)

1. The problem and the data in a short paragraph
2. The models: one sentence each in your own words
3. One results table (validation and test, per model)
4. Two or three plots (best and worst predictions)
5. What worked, what did not, and your best guess why
6. What you would try next

Honest negative results are welcome. A report where the FNO loses to the U-Net is fine if you explain it.

## Final deliverable

- Report (PDF or Notion/Google Doc)
- Cleaned code in a GitHub repo of yours
- Your completed learning doc
- A 5-minute demo in the last group meeting

## Optional extensions

- Geo-FNO or a graph-based model on the [AirfRANS dataset](https://github.com/Extrality/AirfRANS), which has irregular meshes ([paper](https://arxiv.org/abs/2212.07564))
- Add a physics term to the loss
- Try a bigger or smaller model and plot error vs parameters
