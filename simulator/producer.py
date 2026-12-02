import json
import time
import random
from simulator.generators.transaction_generator import generate_normal_transaction
from simulator.fraud_patterns.patterns import inject_sim_swap_ato, inject_agent_collusion


def run_producer(rate_per_sec: float = 5.0, fraud_ratio: float = 0.05):
    print("Starting Mobile Money Transaction Simulator...")
    try:
        while True:
            tx = generate_normal_transaction()
            if random.random() < fraud_ratio:
                tx = random.choice([inject_sim_swap_ato, inject_agent_collusion])(tx)
            print(json.dumps(tx))
            time.sleep(1.0 / rate_per_sec)
    except KeyboardInterrupt:
        print("Simulator stopped.")


if __name__ == "__main__":
    run_producer()
