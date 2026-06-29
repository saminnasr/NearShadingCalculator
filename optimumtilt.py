import math

import pandas as pd
import streamlit as st


st.title("☀️ PV Array Spacing Calculator")

st.subheader("Near Shading Calculation")

col1, col2 = st.columns(2)

with col1:
    L = st.number_input("Panel Length, L (m)", min_value=0.0, value=2.2)
    Z = st.number_input(
        "Tilt Angle, Z (°)",
        min_value=0.0,
        max_value=90.0,
        value=30.0,
    )

with col2:
    delta = st.number_input("Solar Declination, δ (°)", value=-23.45)
    phi = st.number_input("Latitude, φ (°)", value=35.0)

st.markdown(
    "**Percentage of the day length**  \n"
    "which there is no shading effect on rows"
)

c = st.number_input("c", value=1.0)

if st.button("Calculate"):

    # Degree → Radian
    phi_r = math.radians(phi)
    delta_r = math.radians(delta)
    Z_r = math.radians(Z)

    # Sunset hour angle (ωs)
    cos_ws = -math.tan(phi_r) * math.tan(delta_r)
    cos_ws = max(-1.0, min(1.0, cos_ws))

    ws_r = math.acos(cos_ws)
    ws = math.degrees(ws_r)

    # N = (2/15)ωs
    N = (2 / 15) * ws

    # Hour angle
    omega = (15 / 2) * N * c
    omega_r = math.radians(omega)

    # Solar altitude α
    sin_alpha = (
        math.sin(phi_r) * math.sin(delta_r)
        + math.cos(phi_r) * math.cos(delta_r) * math.cos(omega_r)
    )

    sin_alpha = max(-1.0, min(1.0, sin_alpha))
    alpha_r = math.asin(sin_alpha)
    alpha = math.degrees(alpha_r)

    # Solar azimuth β
    cos_beta = (
        math.sin(phi_r) * math.sin(alpha_r) - math.sin(delta_r)
    ) / (
        math.cos(alpha_r) * math.cos(phi_r)
    )

    cos_beta = max(-1.0, min(1.0, cos_beta))
    beta_r = math.acos(cos_beta)
    beta = math.degrees(beta_r)

    # Geometry
    D1 = L * math.cos(Z_r)
    H = L * math.sin(Z_r)
    L_prime = H / math.tan(alpha_r)
    D2 = math.cos(beta_r) * L_prime
    D = D1 + D2

    results = pd.DataFrame(
        {
            "Parameter": [
                "ωs (deg)",
                "N (hours)",
                "ω (deg)",
                "α (deg)",
                "β (deg)",
                "H (m)",
                "L′ (m)",
                "D1 (m)",
                "D2 (m)",
                "PV Array Spacing D (m)",
            ],
            "Value": [
                f"{ws:.2f}",
                f"{N:.2f}",
                f"{omega:.2f}",
                f"{alpha:.2f}",
                f"{beta:.2f}",
                f"{H:.3f}",
                f"{L_prime:.3f}",
                f"{D1:.3f}",
                f"{D2:.3f}",
                f"{D:.3f}",
            ],
        }
    )

    st.success("Calculation completed.")
    st.table(results)