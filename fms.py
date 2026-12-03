"""Workflow stage tracker demo.

Every order moves through fixed standard stages. Skipping a stage is rejected,
every move is recorded, and a status report shows where each order stands.
"""
import json
from pathlib import Path

class Workflow:
    def __init__(self, stages, orders):
        self.stages = stages
        self.orders = {o["id"]: o for o in orders}

    @classmethod
    def load(cls, path):
        data = json.loads(Path(path).read_text())
        return cls(data["stages"], data["orders"])

    def advance(self, order_id):
        o = self.orders[order_id]
        i = self.stages.index(o["stage"])
        if i + 1 >= len(self.stages):
            raise ValueError(f"{order_id} is already at the final stage")
        o["stage"] = self.stages[i + 1]
        o["history"].append(o["stage"])
        return o["stage"]

    def move_to(self, order_id, stage):
        o = self.orders[order_id]
        if self.stages.index(stage) != self.stages.index(o["stage"]) + 1:
            raise ValueError("stages must be completed in order, no skipping")
        return self.advance(order_id)

    def status(self):
        return [f"{o['id']} ({o['customer']}): {o['stage']} [{self.stages.index(o['stage']) + 1}/{len(self.stages)}]"
                for o in self.orders.values()]

if __name__ == "__main__":
    wf = Workflow.load(Path(__file__).parent / "data" / "workflow.json")
    wf.advance("ORD-002")
    print("\n".join(wf.status()))
