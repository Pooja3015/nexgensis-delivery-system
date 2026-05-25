# FastBox Delivery System

## Overview

This project simulates a one-day delivery operation for a fictional logistics company called FastBox.

The system:
- Reads delivery data from JSON files
- Assigns packages to the nearest delivery agent
- Simulates deliveries
- Calculates total travel distance
- Generates performance reports

---

## Features

- Dynamic JSON parsing
- Euclidean distance calculation
- Nearest-agent assignment
- Delivery simulation
- Report generation
- Multiple test case support
- Automatic JSON report export

---

## Technologies Used

- Python 3
- JSON
- Math module

---

## Project Structure

delivery-system/
│
├── main.py
├── README.md
├── requirements.txt
├── base_case.json
├── test_case_1.json
├── test_case_2.json
├── test_case_3.json
├── test_case_4.json
├── test_case_5.json
├── test_case_6.json
├── test_case_7.json
├── test_case_8.json
├── test_case_9.json
├── test_case_10.json

---

## How to Run

Open terminal inside project folder and run:

```bash
python main.py base_case.json
```

Example:

```bash
python main.py test_case_1.json
```

---

## Output

The program generates:
- Console delivery report
- JSON report file

Example:

```bash
report_test_case_1.json
```

---

## Distance Formula

Euclidean distance is used:

distance = √((x2 - x1)^2 + (y2 - y1)^2)

---

## Assumptions

1. One package is delivered at a time.
2. Agents do not return to original position after delivery.
3. Nearest agent is selected using Euclidean distance.
4. Lowest efficiency value is considered best agent.
5. Tie-breaking uses the first nearest agent found.
6. Program supports both dictionary and list JSON formats.

---

## Testing

The program was tested using:
- base_case.json
- test_case_1.json to test_case_10.json

All test cases executed successfully without errors.