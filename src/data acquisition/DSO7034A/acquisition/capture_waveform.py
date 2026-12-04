from pathlib import Path
from datetime import datetime

import numpy as np
import pandas as pd
import pyvisa

SCOPE_IP = "169.254.254.254"
CHANNEL = "CHANnel1"
OUTPUT_DIR = Path("data/raw")
OUTPUT_DIR.mkdir(parents=True, exist_ok = True)

resource = f"TCPIP0::{SCOPE_IP}::inst0::INSTR"
rm = pyvisa.ResourceManager()
scope = None

try:
    print("Connecting to DSO7034A...")

    scope = rm.open_resource(resource)

    scope.timeout = 30000

    scope.chunk_size = 1024 * 1024

    scope.write_termination = "\n"
    scope.read_termination = "\n"

    print(scope.query("*IDN?"))

    scope.write(f":DIGitize {CHANNEL}")

    # Select waveform source and transfer format
    scope.write(f":WAVeform:SOURce {CHANNEL}")
    scope.write(":WAVeform:FORMat BYTE")

    # Read the ten-field waveform preamble
    preamble_text = scope.query(":WAVeform:PREamble?")
    fields = [float(v) for v in preamble_text.strip().split(",")]

    if len(fields) != 10:
        raise RuntimeError(
            f"Expected 10 preamble fields, have {len(fields)} only, received {preamble_text}"
        )

    (fmt, acq_type, npoints, avg_count, x_increment, x_origin, x_reference, y_increment, y_origin, y_reference) = fields

    # Read the binary waveform block

    raw = scope.query_binary_values(
        ":WAVeform:DATA?",
        datatype = "B",
        is_big_endian = False,
        header_fmt = "ieee",
        expect_termination = True
    )

    raw = np.asarray(raw, dtype = np.float64)

    if raw.size  == 0:
        raise RuntimeError("No waveform samples were returned")

    # Reconstruct time and voltage from preamble scaling
    index = np.arange(raw.size, dtype = np.float64)

    time_s = (index - x_reference) *  x_increment + x_origin
    voltage_v = (raw - y_reference) * y_increment + y_origin

    # Save samples and metadata
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    csv_path = OUTPUT_DIR / f"dso7034a_ch1_{timestamp}.csv"

    pd.DataFrame({
        "sample_index" : index.astype(int),
        "time_s" : time_s,
        "voltage_V" : voltage_v,
        "raw_sample" : raw
    }).to_csv(csv_path, index = False)

    print(f"Saved: {csv_path}")
    print(f"Samples received: {raw.size}")
    print(f"Time increment: {x_increment} s")
    print(f"Voltage increment: {y_increment} V/count")
    print(f"Minimum voltage: {voltage_v.min():.6g} V") # set precision to 6 figures
    print(f"Maximum voltage: {voltage_v.max():.6g} V") # set precision to 6 figures

finally:
    if scope is not None:
        scope.close()
    rm.close()

    