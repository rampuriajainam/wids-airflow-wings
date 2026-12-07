# Week 5: Unseen wings, comparison, report

Goal: find out which model works best on wing shapes it never saw, and write it up honestly.

## Tasks

1. Evaluate every model on the test set: wing shapes never seen in training. Report the error per channel.
2. Compare validation error with test error for each model. Which one gets worse the most?
3. Plot the 3 worst test predictions of your best model. What is special about those wings?
4. Run every model on inputs downsampled to 64 by 64. The FNO is supposed to handle a different grid size better. Does your result agree? Say what you did for the CNN and U-Net.
5. Time one forward pass of each model on the GPU and compare with the hours a CFD run takes.
6. Train your final models with seeds 0, 1 and 2 if you have not already, and fill in your results CSV as described in the [study protocol](../PROTOCOL.md).
7. Write the report.

## Report (2 pages)

1. The problem and the data, in a short paragraph
2. The models, one sentence each in your own words, and why you picked your week 4 model
3. One results table (validation and test, per model)
4. Two or three plots (best and worst predictions)
5. What worked, what did not, and your best guess why
6. What you would try next

A report where the FNO loses to the U-Net is fine if you explain it.

## Final deliverable

- Report (PDF or Google Doc)
- Your code in a GitHub repo of yours (including your week 4 model)
- Your notes (shown in the meeting, not submitted)
- Your results CSV, added to the results folder by pull request
- A 5-minute demo in the last group meeting

## Optional

- Look at the worst cases from step 3 across all models: do they all fail on the same wings?
