# Workflow Management System (FMS)

An end-to-end workflow planning system built at **Abhaya International** and connected to accounting, so work and money are tracked in the same place.

> The source code is not public. This repository documents how the system works. A live walkthrough is available on request.

## The problem

Each department ran its own process in its own way. Managers could not see where a job was stuck, and the accounts team learned about work only after it was finished.

## Features

- **Standard process stages** for every department: Plan, Approve, Execute, Account, Close
- **Live status** of every task, so managers see where each job is at any moment
- **Planned vs actual** time at each stage, so delays show up early
- **Integrated with the accounting workflow**: the Account stage feeds the accounts team directly

## How it works

```
Plan  ->  Approve  ->  Execute  ->  Account  ->  Close
  |          |            |            |           |
  +----------+------------+------------+-----------+
                 live status and stage timestamps
                              |
                              v
                 Manager view: open jobs, stage, delays
```

## Tech stack

Google Apps Script, Google Sheets, process design, accounting workflow integration

## My role

I mapped each department's process, designed the standard stages, and built the system and its link to accounting.

## Author

**Saurabh Kumar Sharma**, Automation Specialist  
[Portfolio](https://mrsaurabhkumarsharma.github.io) · [LinkedIn](https://www.linkedin.com/in/saurabh-sharma-7aa432416) · mrsaurabhkumarsharma@gmail.com
