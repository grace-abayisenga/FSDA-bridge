#!/usr/bin/env python3

import numpy as np
import pyfsda

TOL = 1e-9

# MATLAB reference values
matlab_obj = 0.115663771653685

matlab_weights = np.array([
    0.333333333333333,
    0.333333333333333,
    0.333333333333333
])

matlab_siz = np.array([
    [0, 8, 2.9520295202952],
    [1, 91, 33.5793357933579],
    [2, 81, 29.8892988929889],
    [3, 91, 33.5793357933579]
])

eng = pyfsda.FsdaEngine.start(
    "tkmeans",
    check_version=False
)

try:
    Y = eng.call("load", "geyser2.txt")

    out = pyfsda.tkmeans(Y, 3, 0.03)

    py_obj = float(out["obj"])
    py_weights = np.asarray(out["weights"]).reshape(-1)
    py_siz = np.asarray(out["siz"])

    assert abs(py_obj - matlab_obj) < TOL
    assert np.allclose(py_weights, matlab_weights, atol=TOL)
    assert np.allclose(py_siz, matlab_siz, atol=TOL)

    print("PASS")

finally:
    eng.stop()