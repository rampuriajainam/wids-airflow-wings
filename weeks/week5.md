# Week 5: Unseen wings, comparison, report

Goal: find out which model works best on wing shapes it never saw, and write it up honestly.

## Tasks

1. Evaluate every model on the test set: wing shapes never seen in training. Report the error per channel.
2. Compare validation error with test error for each model. Which one gets worse the most?
3. Plot the 3 worst test predictions of your best model. What is special about those wings?
4. Write the report.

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
- A 5-minute demo in the last group meeting

## Optional

- Time one forward pass of each model and compare with the hours a CFD run takes
- Run the models on 64 by 64 inputs: the FNO is supposed to handle a different grid size better
