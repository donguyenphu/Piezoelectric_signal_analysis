import sys
import os
import math
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import pyvisa
from datetime import datetime
from pathlib import Path

SCOPE_IP = "169.254.254.254"
RESOURCE = f"TCPIP0::{SCOPE_IP}::inst0::INSTR"
RUN_DURATION = 10

OUTPUT_DIR_PPM = Path("data/live/ppm")
OUTPUT_DIR_MIN = Path("data/live/min")
OUTPUT_DIR_MAX = Path("data/live/max")
OUTPUT_DIR_RMS = Path("data/live/rms")

OUTPUT_DIR_PPM.mkdir(parents = True, exist_ok = True)
OUTPUT_DIR_MIN.mkdir(parents = True, exist_ok = True)
OUTPUT_DIR_MAX.mkdir(parents = True, exist_ok = True)
OUTPUT_DIR_RMS.mkdir(parents = True, exist_ok = True)

if len(sys.argv) > 1:
    freq_input = sys.argv[1]
else:
    raise ValueError("Please provide a value, e.g., python visualization/live_monitor.py 60")

def rms(v):
    sum = 0
    for value in v:
        sum = sum + value * value

    return np.sqrt(sum / len(v))

def adjacent_pk_pk(v, t=None, delta=None):
    """
    Average of all adjacent peak<->trough voltage differences in ONE capture.

    v     : 1-D array of voltages for a single capture
    t     : optional time array (to also get the average peak-to-peak period)
    delta : minimum voltage swing that counts as a real reversal.
            Default = 10 % of the capture's full range (rejects quantization steps / noise).
    """
    v = np.asarray(v, dtype=float)
    
    if delta is None:
        delta = 0.10 * (v.max() - v.min())

    vmax = np.max(v)
    vmin = np.min(v)
    vrms = rms(v)

    hi_i = lo_i = 0
    direction = 0            # 0 = undecided, +1 = rising (hunting a peak), -1 = falling (hunting a trough)
    extrema = []             # (index, +1 for peak / -1 for trough)

    for k in range(1, len(v)):
        x = v[k]

        if direction == 0:                       # haven't seen a clear slope yet
            if x > v[hi_i]: hi_i = k
            if x < v[lo_i]: lo_i = k
            if x - v[lo_i] > delta:              # rose by more than delta
                direction, hi_i = +1, k
            elif v[hi_i] - x > delta:            # fell by more than delta
                direction, lo_i = -1, k

        elif direction == +1:                    # rising: track the highest point
            if x > v[hi_i]:
                hi_i = k
            elif v[hi_i] - x > delta:            # dropped by > delta -> that was a peak
                extrema.append((hi_i, +1))
                direction, lo_i = -1, k

        else:                                    # falling: track the lowest point
            if x < v[lo_i]:
                lo_i = k
            elif x - v[lo_i] > delta:            # rose by > delta -> that was a trough
                extrema.append((lo_i, -1))
                direction, hi_i = +1, k

    if len(extrema) < 2:
        return vmax, vmin, vrms, np.nan, np.array([]), extrema, np.nan

    idx = np.array([e[0] for e in extrema])
    vals = v[idx]
    vpp = np.abs(np.diff(vals))                  # each adjacent peak<->trough pair
    mean_vpp = vpp.mean()

    # optional: average time between adjacent peaks (period)
    mean_period = np.nan
    if t is not None:
        peak_idx = np.array([i for i, kind in extrema if kind == +1])
        if len(peak_idx) > 1:
            mean_period = np.diff(np.asarray(t)[peak_idx]).mean()

    return vmax, vmin, vrms, mean_vpp, vpp, extrema, mean_period

start_time = time.perf_counter() # return in seconds

# Set up pyVISA
rm = pyvisa.ResourceManager()
scope = None
CHANNEL = "CHANnel1"

i_all_ppm = []
t_all_ppm = [] 
v_all_ppm = [] 
r_all_ppm = []

i_all_max = []
t_all_max = []
v_all_max = []
r_all_max = []

i_all_min = []
t_all_min = []
v_all_min = []
r_all_min = []

i_all_rms = []
t_all_rms = []
v_all_rms = []
r_all_rms = []

# Set up graph
fig, ax = plt.subplots(figsize = (10, 5))
(line,) = ax.plot([], [])
ax.set_xlabel("Time (s)")
ax.set_ylabel("Voltage (V)")
ax.set_ylim(-0.07, 0.07)
ax.set_title("DSO7034A Repeated Waveform Monitoring")
ax.grid(True)

index = 0

try:
    scope = rm.open_resource(RESOURCE)
    scope.timeout = 30000
    scope.write_termination = "\n"
    scope.read_termination = "\n"

    scope.write(f"WAVeform:SOURce {CHANNEL}")
    scope.write(":WAVeform:FORmat BYTE")

    plt.ion()
    while (plt.fignum_exists(fig.number)) and (time.perf_counter() - start_time < RUN_DURATION):
        scope.write(f":DIGitize {CHANNEL}")

        p = [float(v) for v in scope.query(":WAVeform:PREamble?").strip().split(",")]

        if len(p) != 10:
            raise RuntimeError(f"Unexpected preamble: {p}")

        (_, _, _, _, dx, xorg, xref, dy, yorg, yref) = p

        raw = scope.query_binary_values(
            ":WAVeform:DATA?",
            datatype = "B",
            is_big_endian = False,
            header_fmt = "ieee",
            expect_termination = True
        )

        raw = np.asarray(raw, dtype = np.float64)

        i = np.arange(raw.size, dtype = np.float64)
        t = (i - xref) * dx + xorg
        v = (raw - yref) * dy + yorg
        r = raw

        vmax, vmin, vrms, mean_vpp, vpp_list, extrema, period = adjacent_pk_pk(v, t)

        print(f"pairs found      : {len(vpp_list)}")
        print(f"mean adjacent Vpp: {mean_vpp:.5f} V")
        print(f"maximum voltage: {vmax:.5f} V")
        print(f"minimum voltage: {vmin:.5f} V")
        print(f"RMS voltage: {vrms:.5f} V")
        print(f"mean period      : {period:.3e} s")

        i_all_ppm.append(i.max())
        t_all_ppm.append(time.perf_counter() - start_time)
        v_all_ppm.append(mean_vpp)
        r_all_ppm.append(r.mean())

        i_all_max.append(i.max())
        t_all_max.append(time.perf_counter() - start_time)
        v_all_max.append(vmax)
        r_all_max.append(r.mean())

        i_all_min.append(i.max())
        t_all_min.append(time.perf_counter() - start_time)
        v_all_min.append(vmin)
        r_all_min.append(r.mean())

        i_all_rms.append(i.max())
        t_all_rms.append(time.perf_counter() - start_time)
        v_all_rms.append(vrms)
        r_all_rms.append(r.mean())

        line.set_data(t, v)
        ax.autoscale_view()
        ax.relim()
        fig.canvas.draw_idle()
        fig.canvas.flush_events()
        plt.pause(float.fromhex('0x0.0000000000001p-1022')) # smallest positive representable subnormal number - nearly continuously acquiring data

    folder_name = sys.argv[1]

    save_dir_ppm = OUTPUT_DIR_PPM / folder_name
    save_dir_min = OUTPUT_DIR_MIN / folder_name
    save_dir_max = OUTPUT_DIR_MAX / folder_name
    save_dir_rms = OUTPUT_DIR_RMS / folder_name

    os.makedirs(save_dir_ppm, exist_ok = True)
    os.makedirs(save_dir_min, exist_ok = True)
    os.makedirs(save_dir_max, exist_ok = True)
    os.makedirs(save_dir_rms, exist_ok = True)

    data_csv = [[save_dir_ppm / "dso7034a_ch1_ppm.csv", i_all_ppm, t_all_ppm, v_all_ppm, r_all_ppm],
                [save_dir_min / "dso7034a_ch1_min.csv", i_all_min, t_all_min, v_all_min, r_all_min],
                [save_dir_max / "dso7034a_ch1_max.csv", i_all_max, t_all_max, v_all_max, r_all_max],
                [save_dir_rms / "dso7034a_ch1_rms.csv", i_all_rms, t_all_rms, v_all_rms, r_all_rms],]

    for value in data_csv:
        pd.DataFrame({
            "sample_index" : value[1],
            "time_s" : value[2],
            "voltage_V" : value[3],
            "raw_sample" : value[4]
        }).to_csv(
            value[0],
            mode = "a", # append
            index = False,
            header = not value[0].exists() or value[0].stat().st_size == 0
        )

    plt.close('all')

    

finally:
    if scope is not None:
        scope.close()
    rm.close()
    plt.ioff()
    plt.show()

