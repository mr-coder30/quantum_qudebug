from circuit_builder import CircuitBuilder
import math

cb = CircuitBuilder(2)

cb.add_gate("h", target=0)
cb.add_gate("cx", target=1, control=0)
cb.add_gate("rz", target=0, param=math.pi / 2)

print("Full circuit:")
print(cb.build())

print("\nCircuit up to step 0:")
print(cb.build(upto=0))

print("\nCircuit up to step 1:")
print(cb.build(upto=1))
