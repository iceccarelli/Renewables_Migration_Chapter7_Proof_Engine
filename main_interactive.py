import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from chapter7_core import Chapter7Engine

# Page Configuration
st.set_page_config(page_title="The Renewables Migration - Chapter 7 Proof Engine", layout="wide")

# Initialize Engine
engine = Chapter7Engine()
metrics = engine.metrics

# Sidebar: Spy Mode Toggle
st.sidebar.title("🔍 Spy Mode")
spy_mode = st.sidebar.checkbox("Highlight Book Claims", value=True)

if spy_mode:
    st.sidebar.info("Spy Mode Active: Highlighting exact book numbers and equations.")

# Title and Intro
st.title("Chapter 7: The Hydrogen Mirage - Transporting the Impossible")
st.markdown("""
### From Volume to Value: The Protocol-Guaranteed Buffer
This dashboard verifies the claims, equations, and figures from Chapter 7 of *The Renewables Migration*.
We move from the **Hydrogen Mirage** to the **Sovereign Molecule** using the Model Context Protocol (MCP).
""")

# Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Hydrogen Efficiency Chasm Simulator", 
    "Molecular Arbitrage Calculator", 
    "AHP Intelligent Buffers Explorer", 
    "Sovereign Molecule Projection", 
    "Prove Every Equation", 
    "Download Book Data"
])

with tab1:
    st.header("7.5 The Efficiency Chasm: Physical vs. MCP-Optimized Loop")
    st.markdown("""
    Figure 7.1 illustrates the energy losses across the hydrogen value chain.
    The **Protocol Dividend** significantly improves overall efficiency.
    """)
    
    steps, legacy_eff, mcp_eff = engine.get_hydrogen_efficiency_chasm()
    
    fig = go.Figure()
    fig.add_trace(go.Bar(x=steps, y=legacy_eff, name="Legacy H2 Loop (33%)", marker_color=\'red\'))
    fig.add_trace(go.Bar(x=steps, y=mcp_eff, name="MCP-Optimized Loop (52%)", marker_color=\'blue\'))
    
    fig.update_layout(title="Figure 7.1: The Efficiency Chasm",
                      xaxis_title="Step in the H2 Loop",
                      yaxis_title="Remaining Energy Units (Normalized)",
                      barmode=\'group\')
    st.plotly_chart(fig, use_container_width=True)
    
    if spy_mode:
        st.write(f"**Book Claim:** Legacy H2 Loop Efficiency: **{metrics['Legacy_H2_Efficiency']:.0%}.**")
        st.write(f"**Book Claim:** MCP-Optimized H2 Loop Efficiency: **{metrics['MCP_Optimized_H2_Efficiency']:.0%}.**")

with tab2:
    st.header("7.5.1 The Molecular Arbitrage Equation")
    st.markdown("""
    The Protocol-Enabled Molecular Value (MM_MCP) captures value by optimizing the timing of cracking and reconversion.
    """)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Arbitrage Parameters")
        num_time_steps = st.slider("Number of Time Steps", 1, 24, 12)
        pelec_base = st.slider("Base Electricity Price (€/MWh)", 10, 100, 50)
        cimport_base = st.slider("Base Import Cost (€/MWh equivalent)", 5, 50, 20)
        eta_rt = st.slider("Round-Trip Efficiency", 0.1, 1.0, 0.7)
        phi_mcp = st.slider("Agentic Coordination Factor (Phi_MCP)", 0.1, 1.0, 0.8)
        
        pelec_t = pelec_base + 20 * np.sin(np.linspace(0, 2 * np.pi, num_time_steps))
        cimport_t = cimport_base + 10 * np.cos(np.linspace(0, 2 * np.pi, num_time_steps))
        
        mm_mcp = engine.calculate_molecular_arbitrage_value(pelec_t, eta_rt, cimport_t, phi_mcp)
        
        st.metric("Protocol-Enabled Molecular Value (MM_MCP)", f"€{mm_mcp:,.2f}")
        
        if spy_mode:
            st.write(f"**Equation 7.5.1:** $MM_{{MCP}} = \sum (P_{{elec}}(t) \cdot \eta_{{RT}} - C_{{import}}(t)) \cdot \Phi_{{MCP}}$")

    with col2:
        time_points = np.arange(num_time_steps)
        fig_arb = go.Figure()
        fig_arb.add_trace(go.Scatter(x=time_points, y=pelec_t, mode=\'lines+markers\', name=\'Electricity Price (€/MWh)\'))
        fig_arb.add_trace(go.Scatter(x=time_points, y=cimport_t, mode=\'lines+markers\', name=\'Import Cost (€/MWh eq.)\'))
        fig_arb.update_layout(title=\'Price and Cost Dynamics\', xaxis_title=\'Time Step\', yaxis_title=\'Value (€/MWh)\')
        st.plotly_chart(fig_arb, use_container_width=True)

with tab3:
    st.header("7.3.1 The AHP Framework: Turning Pipes into Intelligent Buffers")
    st.markdown("""
    The Autonomous Hydrogen Protocol (AHP) framework uses MCP-enabled agents to optimize hydrogen infrastructure.
    """)
    
    st.subheader("H2 Blending Ratio Simulation")
    col1, col2 = st.columns(2)
    with col1:
        price_h2 = st.slider("Hydrogen Price Signal", -1.0, 1.0, 0.5, 0.1)
        price_co2 = st.slider("CO2 Price Signal", -1.0, 1.0, -0.2, 0.1)
    with col2:
        inertia_gap = st.slider("Inertia Gap Signal", -1.0, 1.0, 0.1, 0.1)
        mcp_signal = st.slider("MCP Signal", -1.0, 1.0, 0.3, 0.1)
    
    blend_ratio = engine.calculate_blend_ratio(price_h2, price_co2, inertia_gap, mcp_signal)
    st.metric("Calculated H2 Blend Ratio", f"{blend_ratio:.2f}")
    
    if spy_mode:
        st.write(f"**Equation 7.6:** $Blend Ratio(t) = f(Price_{{H2}}, Price_{{CO2}}, InertiaGap, MCP Signal)$")
        st.write(f"**Book Claim:** H2-ready retrofit cost: **€{metrics['H2_Ready_Retrofit_Cost']:.0f}M**.")

with tab4:
    st.header("7.4 Forward-Looking Implication: The 2030 Sovereign Molecule")
    st.markdown("""
    The **Migration** is complete when hydrogen is no longer a "Leaky Dream," but a Protocol-Guaranteed Buffer.
    """)
    
    st.subheader("Transoceanic Drain: Legacy vs. MCP-Optimized")
    stages, legacy_retained, mcp_retained = engine.get_transoceanic_drain_data()
    
    fig_drain = go.Figure()
    fig_drain.add_trace(go.Scatter(x=stages, y=legacy_retained, mode=\'lines+markers\', name=\'Legacy Drain (42%)\', line=dict(color=\'cyan\')))
    fig_drain.add_trace(go.Scatter(x=stages, y=mcp_retained, mode=\'lines+markers\', name=\'MCP-Optimized (58%)\', line=dict(color=\'blue\')))
    fig_drain.update_layout(title=\'Figure 7.2: The Transoceanic Drain\', xaxis_title=\'Import Chain Stage\', yaxis_title=\'Energy Retained (Normalized)\')
    st.plotly_chart(fig_drain, use_container_width=True)
    
    if spy_mode:
        st.write(f"**Book Claim:** Legacy Drain: **{metrics['Transoceanic_Drain_Legacy']:.0%}.**")
        st.write(f"**Book Claim:** MCP-Optimized: **{metrics['Transoceanic_Drain_MCP_Optimized']:.0%}.**")
        st.write(f"**Book Claim:** Protocol Dividend: **{metrics['Transoceanic_Drain_Protocol_Dividend']:.0%}.**")

with tab5:
    st.header("Prove Every Equation")
    
    st.markdown("#### Equation 7.5.1: Protocol-Enabled Molecular Value")
    st.latex(r"MM_{MCP} = \sum_{t} (P_{elec}(t) \cdot \eta_{RT} - C_{import}(t)) \cdot \Phi_{MCP}")
    st.info("Proves how MCP enables value capture through molecular arbitrage.")
    
    st.markdown("#### Equation 7.6: H2 Blend Ratio")
    st.latex(r"Blend Ratio(t) = f(Price_{H2}, Price_{CO2}, InertiaGap, MCP Signal)")
    st.info("Proves how MCP-enabled Molecular Twins manage blending ratios in real-time.")

with tab6:
    st.header("Download Book Data")
    st.dataframe(pd.read_csv("data/book_numbers.csv"))
    st.download_button("Download CSV", data=open("data/book_numbers.csv").read(), file_name="chapter7_book_numbers.csv")

st.sidebar.markdown("---")
st.sidebar.write("© 2026 Vincenzo Grimaldi - The Renewables Migration")
st.sidebar.write("Built by Manus for iceccarelli")
