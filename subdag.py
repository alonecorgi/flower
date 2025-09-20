import networkx as nx
import matplotlib.pyplot as plt

class SubDAG:
    def __init__(self, device_id):
        self.device_id = device_id
        self.dag = nx.DiGraph()
        self.latest_tip = None

    def add_aggregation(self, round_id, params):
        node_id = f"{self.device_id}_round{round_id}"
        self.dag.add_node(node_id, params=params)

        # 新的節點連到上一個 tip
        if self.latest_tip:
            self.dag.add_edge(self.latest_tip, node_id)

        self.latest_tip = node_id
        print(f"[{self.device_id}] 新增聚合結果: {node_id}")

    def get_latest_tip(self):
        return self.latest_tip

    def visualize(self):
        plt.figure(figsize=(6,4))
        nx.draw(self.dag, with_labels=True, node_size=1200, 
                node_color="lightblue", font_size=8, arrows=True)
        plt.title(f"SubDAG of {self.device_id}")
        plt.show()
