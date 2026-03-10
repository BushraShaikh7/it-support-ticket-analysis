# IT Support Ticket Analysis — Stage 1

This project analyses an IT support ticket dataset using Python.

The goal is to understand patterns in support requests and identify areas that may require operational improvement.

## Dataset

The dataset contains **20,000 IT support tickets** with information such as:

- ticket subject
- ticket body
- ticket priority
- ticket type
- support queue
- issue tags
- language

## Tools Used

- Python
- Pandas
- Matplotlib
- VS Code

## Stage 1 Analysis

In this stage the focus was on **exploratory data analysis (EDA)**.

The following questions were explored:

- What is the distribution of ticket priorities?
- What types of tickets occur most frequently?
- Which support teams receive the most tickets?
- Which queues handle the highest number of high-priority issues?

## Key Findings

- Medium priority tickets are the largest category (~40.7%)
- High priority tickets are also significant (~39.0%)
- Incident tickets represent the most common ticket type
- Technical Support receives the highest number of tickets

These findings may indicate potential product stability issues or areas where user experience could be improved.

## Visualisations

### Ticket Priority Distribution

![Priority Distribution](priority_distribution.png)

### High Priority Tickets by Queue

![High Priority Queue](high_priority_by_queue.png)

## Files

- `ticket_analysis.py` – main Python analysis script
- `dataset-tickets-multi-lang-4-20k.csv` – dataset used
- `priority_distribution.png` – priority distribution chart
- `high_priority_by_queue.png` – queue analysis chart

## Next Stage

Future stages will explore deeper relationships between:

- ticket type vs priority
- queue vs issue category
- tag patterns for recurring issues
