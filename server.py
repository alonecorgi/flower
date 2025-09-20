import flwr as fl

#strategy = fl.server.strategy.FedAvg()
strategy = fl.server.strategy.FedAvg(
    min_fit_clients=1,
    min_evaluate_clients=1,
    min_available_clients=1,
)

if __name__ == "__main__":
    fl.server.start_server(
        server_address="0.0.0.0:8080",
        config=fl.server.ServerConfig(num_rounds=3),
        strategy=strategy,
    )
