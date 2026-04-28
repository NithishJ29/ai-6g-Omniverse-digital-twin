from src.simulation import NetworkSimulation
from src.optimizer import RuleBasedOptimizer
from src.controller import apply_actions
from config import SIMULATION_STEPS

sim = NetworkSimulation()
optimizer = RuleBasedOptimizer()

sim.initialize()

for step in range(SIMULATION_STEPS):
    state = sim.step()

    actions = optimizer.decide(sim)
    apply_actions(sim, actions)

    print(f"Step {step} | Avg SINR: {state['avg_sinr']:.2f}")
