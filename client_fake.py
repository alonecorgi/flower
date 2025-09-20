import flwr as fl
import numpy as np
from subdag import SubDAG

# 建立一個子 DAG，代表這台邊緣裝置
device_dag = SubDAG(device_id="edge1")
round_counter = 0

def generate_fake_weights(size=10):
    return [np.random.rand(size)]

class FakeClient(fl.client.NumPyClient):
    def get_parameters(self, config):
        return generate_fake_weights()

    def fit(self, parameters, config):
        global round_counter

        # 假裝訓練：加一點噪聲
        new_params = [p + np.random.normal(0, 0.01, size=p.shape) for p in parameters]

        # 更新子 DAG：每一輪都存一個新的節點
        round_counter += 1
        device_dag.add_aggregation(round_counter, new_params)

        # 可視化 DAG
        device_dag.visualize()

        return new_params, 100, {}

    def evaluate(self, parameters, config):
        loss = np.random.rand()
        accuracy = np.random.rand()
        return loss, 100, {"accuracy": accuracy}


if __name__ == "__main__":
    fl.client.start_numpy_client(server_address="127.0.0.1:8080", client=FakeClient())
