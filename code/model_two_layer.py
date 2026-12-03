#!/usr/bin/env python3
"""Two-layer illustrative model for the architectural-absorption paper.

Parameters are illustrative, not calibrated. The script reports the baseline
optimum, the uniform-governance comparison and a model-layer friction sweep.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

BASE = {
    "M": dict(c=1.0, v=2.0, f=2.0, kappa=1.0, delta=1.0, gamma=0.4,
              b=1.0, d=1.2, a=1.8, kI=1.0, kR=3.0),
    "T": dict(c=1.0, v=3.0, f=0.5, kappa=1.0, delta=1.0, gamma=0.5,
              b=1.0, d=0.25, a=0.4, kI=1.0, kR=2.0),
}
CHI = 0.2


def absorption(p, o, xI, xR):
    return p["c"] * o * np.exp(-p["gamma"] * xR) / (
        1 + p["f"] / p["kappa"] * o * np.exp(-p["delta"] * xI)
    )


def objective(z, params):
    oM, xIM, xRM, oT, xIT, xRT = z
    if min(oM, oT) < 0 or max(oM, oT) > 1 or min(xIM, xRM, xIT, xRT) < 0:
        return 1e9
    aM = absorption(params["M"], oM, xIM, xRM)
    aT = absorption(params["T"], oT, xIT, xRT)
    value = params["M"]["v"] * aM + params["T"]["v"] * aT + CHI * aM * aT
    for layer, o, xI, xR in [("M", oM, xIM, xRM), ("T", oT, xIT, xRT)]:
        p = params[layer]
        value -= p["d"] * o * np.exp(-p["b"] * xR)
        value -= p["a"] * o ** 2 / 2 + p["kI"] * xI ** 2 / 2 + p["kR"] * xR ** 2 / 2
    return -value


def solve(params, uniform=False, starts=128, seed=1):
    rng = np.random.default_rng(seed)
    bounds = [(0, 1), (0, 5), (0, 5)] * 2
    best = None
    for _ in range(starts):
        x0 = np.array([rng.uniform(0, 1), rng.uniform(0, 2), rng.uniform(0, 2)] * 2)
        if uniform:
            x0 = np.array([x0[0], x0[1], x0[2]] * 2)
            fun = lambda z: objective([z[0], z[1], z[2], z[0], z[1], z[2]], params)
            r = minimize(fun, x0[:3], method="L-BFGS-B",
                         bounds=[(0, 1), (0, 5), (0, 5)],
                         options={"maxiter": 3000, "ftol": 1e-14, "gtol": 1e-10})
            z = np.array([r.x[0], r.x[1], r.x[2], r.x[0], r.x[1], r.x[2]])
        else:
            r = minimize(objective, x0, args=(params,), method="L-BFGS-B",
                         bounds=bounds,
                         options={"maxiter": 3000, "ftol": 1e-14, "gtol": 1e-10})
            z = r.x
        if best is None or r.fun < best[0]:
            best = (r.fun, z, r)
    return best


def summarize(params, uniform=False):
    val, z, r = solve(params, uniform=uniform)
    oM, xIM, xRM, oT, xIT, xRT = z
    return {
        "uniform": uniform,
        "objective": -float(val),
        "o_M": float(oM), "o_T": float(oT),
        "x_I_M": float(xIM), "x_I_T": float(xIT),
        "x_R_M": float(xRM), "x_R_T": float(xRT),
        "A_M": float(absorption(params["M"], oM, xIM, xRM)),
        "A_T": float(absorption(params["T"], oT, xIT, xRT)),
        "success": bool(r.success),
    }


def option_value(params, lam=0.5, beta=1.0, alpha=0.9, dT=3.03):
    """Illustrative two-period option value for the infrastructure layer."""
    base = summarize(params)
    oM, xIM, xRM = base["o_M"], base["x_I_M"], base["x_R_M"]
    CM = params["M"]["c"] * oM * np.exp(-params["M"]["gamma"] * xRM)
    FM = params["M"]["f"] * oM * np.exp(-params["M"]["delta"] * xIM)
    AT = base["A_T"]
    AM = base["A_M"]
    KT = beta * AT
    kappa_eff = params["M"]["kappa"] + lam * KT
    omega = alpha * beta * (params["M"]["v"] + CHI * AT) * lam * CM * FM / (kappa_eff + FM) ** 2
    mT = params["T"]["v"] + CHI * AM
    return {
        "lambda": lam, "beta_T": beta, "alpha": alpha, "d_T": dT,
        "K_T": KT, "kappa_eff_M": kappa_eff,
        "Omega_T": omega, "static_m_T": mT,
        "static_gain": params["T"]["c"] * mT - dT,
        "dynamic_gain": params["T"]["c"] * (mT + omega) - dT,
        "static_open": bool(params["T"]["c"] * mT > dT),
        "dynamic_open": bool(params["T"]["c"] * (mT + omega) > dT),
    }

def main():
    base = summarize(BASE)
    uniform = summarize(BASE, uniform=True)
    sweep = []
    for fM in [0.5, 1.0, 2.0, 4.0]:
        params = {k: dict(v) for k, v in BASE.items()}
        params["M"]["f"] = fM
        s = summarize(params)
        sweep.append({"f_M": fM, **s})
    out = {"baseline": base, "uniform": uniform, "friction_sweep": sweep,
           "option_value": option_value(BASE),
           "parameters": BASE, "chi": CHI,
           "note": "Illustrative parameters; not an empirical calibration."}
    print(json.dumps(out, indent=2))
    out_path = Path(__file__).resolve().parents[1] / "results" / "results_two_layer.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2)


if __name__ == "__main__":
    main()
