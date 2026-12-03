# Workflow Management System (FMS)

End-to-end workflow planning: standard stages, live status of every order, and a hook for accounting once an order reaches invoicing.

> **Demo project.** `data/workflow.json` holds made-up sample orders. This is a small demo of the stage logic, not production code. A real system would keep state in a database or Google Sheet.

## Rules
- Stages are fixed: Enquiry, Quotation, Order, Production, Dispatch, Invoice.
- An order can only move to the next stage, never skip one.
- Every move is appended to the order history.

## Run
```
python fms.py
python -m unittest discover -s tests
```
