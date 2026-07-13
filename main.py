import os

os.system("clear")

synapses = []
thresholds = []
potentials = []
decay_rate = 0.0002

def explode(neuron):
 global potentials, synapses
 for a in range(len(synapses[neuron])):
  potentials[a] += potentials[neuron]
 potentials[neuron] = 0

def check():
	global thresholds, potentials, decay_rate
	for a in range(len(potentials)):
		if potentials[a] > thresholds[a]:
			explode(a)
		potentials[a] -= decay_rate

def make_neurons(neurons):
 global thresholds, synapses, potentials
 for a in range(neurons):
  thresholds.append(10)
  potentials.append(0)
 for a in range(len(synapses)):
  synapses[a].append(0.01)
 for a in range(neurons):
  for b in range(len(synapses) + neurons):
   synapses[b].append(0.01)

while True:
 