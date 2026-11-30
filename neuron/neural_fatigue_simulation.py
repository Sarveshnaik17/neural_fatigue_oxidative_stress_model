from neuron import h, gui
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------
# CREATE NEURON SECTION
# ---------------------------------------

soma = h.Section(name='soma')

soma.L = 20
soma.diam = 20

# Insert Hodgkin-Huxley channels
soma.insert('hh')

# ---------------------------------------
# STIMULATION
# ---------------------------------------

stim = h.IClamp(soma(0.5))

stim.delay = 100
stim.dur = 500

# Fatigue-state reduced stimulation
stim.amp = 0.06

# ---------------------------------------
# RECORDING
# ---------------------------------------

t = h.Vector()
v = h.Vector()

t.record(h._ref_t)
v.record(soma(0.5)._ref_v)

# ---------------------------------------
# SIMULATION SETTINGS
# ---------------------------------------

h.tstop = 700

h.finitialize(-65)
h.continuerun(h.tstop)

# ---------------------------------------
# PLOT RESULTS
# ---------------------------------------

plt.figure(figsize=(10,5))

plt.plot(t, v)

plt.title("Fatigue-State Neuron Activity")

plt.xlabel("Time (ms)")
plt.ylabel("Membrane Potential (mV)")

plt.grid(True)

# Save image
plt.savefig("fatigue_neuron.png", dpi=300)

plt.show()
