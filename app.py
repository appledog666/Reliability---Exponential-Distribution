import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Reliability of the Exponential Survival Function",
    page_icon="📈",
    layout="wide",
)

st.title("Reliability Perspective on the Exponential Survival Law")

st.write(
    "In reliability engineering the survival function gives the probability that a component "
    "is still operating after time t. The memoryless property of exponential lifetimes states that "
    "the survival curve must satisfy the equality below for any non-negative times t and s."
)

st.latex(r"S(t+s) = S(t) S(s)")

st.write(
    "Assuming S(0)=1 and positive values for the survival function, repeated application of the "
    "memoryless property forces S to be exponential with constant failure rate lambda:"
)

st.latex(r"S(t) = e^{-\lambda t}")

st.subheader("Control the failure rate")

failure_rate = st.slider(
    "Select the constant failure rate λ",
    min_value=0.0,
    max_value=2.0,
    value=0.5,
    step=0.05,
    help="Higher failure rates produce faster exponential decay of the survival function.",
)

st.caption(f"Current failure rate: λ = {failure_rate:.2f}")

def solution(t: np.ndarray | float) -> np.ndarray | float:  # type: ignore[valid-type]
    return np.exp(-failure_rate * t)

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Check the memoryless property numerically")
    t_val = st.number_input("Choose t (time in service)", value=0.7, min_value=0.0, format="%.3f")
    s_val = st.number_input("Choose s (additional time)", value=0.4, min_value=0.0, format="%.3f")

    lhs = solution(t_val + s_val)
    rhs = solution(t_val) * solution(s_val)

    st.latex(r"S(t+s) = S(t)S(s)")
    st.write(
        f"S(t+s) = {lhs:.6f} and S(t)S(s) = {rhs:.6f}. "
        "These match up to numerical rounding, confirming the memoryless behaviour."
    )

    st.caption("The exponential survival curve satisfies the relation because:")
    st.latex(r"e^{-\lambda (t+s)} = e^{-\lambda t} e^{-\lambda s}")

with col2:
    st.subheader("Visualise the survival function")
    t_min, t_max = st.slider(
        "Plot range for time t",
        min_value=0.0,
        max_value=10.0,
        value=(0.0, 5.0),
        step=0.5,
    )
    t_values = np.linspace(t_min, t_max, 200)
    values = solution(t_values)

    chart_data = pd.DataFrame({"t": t_values, "S(t)": values})
    chart = (
        alt.Chart(chart_data)
        .mark_line()
        .encode(x="t", y="S(t)")
        .properties(height=300)
    )
    st.altair_chart(chart, use_container_width=True)

st.divider()

st.subheader("Why exponentials?")

with st.expander("Derive the exponential survival curve step by step", expanded=True):
    st.markdown("1. Put s = 0 so the memoryless equation becomes:")
    st.latex(r"S(t) = S(t) S(0)")
    st.markdown("   With S(0)=1 the probability at zero age is certain survival.")
    st.markdown("2. Iterate the relation for integer multiples to obtain:")
    st.latex(r"S(n t) = S(t)^n")
    st.markdown("3. Continuity or differentiability extends this identity to all real times.")
    st.markdown("4. Define the constant failure rate using the one-unit value:")
    st.latex(r"\lambda = -\log S(1)")
    st.markdown("   Substituting back gives the exponential survival curve:")
    st.latex(r"S(t) = e^{-\lambda t}")

col_left, col_right = st.columns([1, 1])

with col_left:
    st.markdown("**Infinitesimal viewpoint**")
    st.markdown("If S is differentiable at zero, define the constant hazard rate as:")
    st.latex(r"\lambda = -S'(0)")
    st.markdown("Differentiating the functional equation with respect to t at t=0 yields the ODE:")
    st.latex(r"S'(s) = -\lambda S(s)")
    st.markdown("Integrating recovers the exponential survival function:")
    st.latex(r"S(s) = e^{-\lambda s}")

with col_right:
    st.markdown("**Logarithmic viewpoint**")
    st.markdown("Assuming S(t) > 0, take logarithms to get the additive Cauchy equation:")
    st.latex(r"\log S(t+s) = \log S(t) + \log S(s)")
    st.markdown("Its linear solutions have the form:")
    st.latex(r"\log S(t) = -\lambda t")
    st.markdown("Exponentiating once more returns the survival function:")
    st.latex(r"S(t) = e^{-\lambda t}")
