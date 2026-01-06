from collections import defaultdict

class OpsCounter:
    def __init__(self):
        self.counts = defaultdict(int)

    def increment(self, key: str):
        self.counts[key] += 1

    def get_count(self, key: str) -> int:
        return self.counts[key]

    def reset(self):
        self.counts.clear()

ops_counter = OpsCounter()
