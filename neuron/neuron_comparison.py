from neuron import h, gui
import matplotlib.pyplot as plt

# ====================================================
# NORMAL NEURON MODEL
# ====================================================

normal = h.Section(name='normal')

normal.L = 20
normal.diam = 20

normal.insert('hh')

stim1 = h.IClamp(normal(0.5))
stim1.delay = 100
stim1.dur = 500
stim1.amp = 0.1

t1 = h.Vector()
v1 = h.Vector()

t1.record(h._ref_t)
v1.record(normal(0.5)._ref_v)

# ====================================================
# FATIGUE-STATE NEURON MODEL
# ====================================================

fatigue = h.Section(name='fatigue')

fatigue.L = 20
fatigue.diam = 20

fatigue.insert('hh')

stim2 = h.IClamp(fatigue(0.5))
stim2.delay = 100
stim2.dur = 500
stim2.amp = 0.06

t2 = h.Vector()
v2 = h.Vector()

t2.record(h._ref_t)
v2.record(fatigue(0.5)._ref_v)

# ====================================================
# RUN SIMULATION
# ====================================================

h.tstop = 700

h.finitialize(-65)

h.continuerun(h.tstop)

# ====================================================
# PLOT RESULTS
# ====================================================

plt.figure(figsize=(12,6))

plt.plot(t1, v1, label="Normal Neuron")
plt.plot(t2, v2, label="Fatigue-State Neuron")

plt.title("Comparison of Normal vs Fatigue-State Neural Activity")

plt.xlabel("Time (ms)")
plt.ylabel("Membrane Potential (mV)")

plt.legend()

plt.grid(True)

# SAVE FIGURE
plt.savefig("neuron_comparison.png", dpi=300)

plt.show()
