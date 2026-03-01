import numpy as np
import pandas as pd

class Chapter7Engine:
    """
    The Renewables Migration - Chapter 7: The Hydrogen Mirage
    Mathematical Engine for Hydrogen Efficiency, Molecular Arbitrage, and Protocol-Driven Resilience.
    """
    def __init__(self, data_path="data/book_numbers.csv"):
        self.metrics = pd.read_csv(data_path).set_index("Metric")["Value"].to_dict()

    def calculate_molecular_arbitrage_value(self, pelec_t, eta_rt, cimport_t, phi_mcp):
        """
        Equation 7.5.1: MM_MCP = sum((Pelec(t) * eta_RT - Cimport(t)) * Phi_MCP)
        Calculates the Protocol-Enabled Molecular Value captured by autonomous agents.
        pelec_t: List or array of electricity prices at time t
        eta_rt: Round-trip efficiency of the conversion process
        cimport_t: List or array of import costs at time t
        phi_mcp: Agentic Coordination Factor
        """
        pelec_t = np.array(pelec_t)
        cimport_t = np.array(cimport_t)
        return np.sum((pelec_t * eta_rt - cimport_t) * phi_mcp)

    def calculate_blend_ratio(self, price_h2, price_co2, inertia_gap, mcp_signal, 
                              k_h2=0.5, k_co2=-0.2, k_inertia=0.1, k_mcp=0.3, base_ratio=0.5):
        """
        Equation 7.6: Blend Ratio(t) = f(PriceH2, PriceCO2, InertiaGap, MCPSignal)
        Calculates the H2 blending ratio in real-time based on various factors.
        """
        # This is a simplified functional form based on the description
        return base_ratio + k_h2 * price_h2 + k_co2 * price_co2 + k_inertia * inertia_gap + k_mcp * mcp_signal

    def get_hydrogen_efficiency_chasm(self):
        """
        Provides data for Figure 7.1: The Efficiency Chasm.
        """
        steps = ["Electrolysis", "Compression", "Transport", "Reconversion", "Delivery"]
        legacy_efficiency = [1.0, 0.85, 0.75, 0.5, 0.33] # Simplified, cumulative
        mcp_efficiency = [1.0, 0.9, 0.85, 0.7, 0.52] # Simplified, cumulative
        return steps, legacy_efficiency, mcp_efficiency

    def get_transoceanic_drain_data(self):
        """
        Provides data for Figure 7.2: The Transoceanic Drain.
        """
        import_chain_stages = ["Wind Input", "Electrolysis", "Shipping", "Cracking", "Delivery"]
        legacy_retained = [1.0, 0.7, 0.5, 0.45, 0.42] # Simplified, cumulative
        mcp_retained = [1.0, 0.8, 0.65, 0.6, 0.58] # Simplified, cumulative
        return import_chain_stages, legacy_retained, mcp_retained

    def prove_efficiency_chasm(self):
        """
        Verifies the legacy and MCP-optimized H2 loop efficiencies from Figure 7.1.
        """
        legacy_book = self.metrics["Legacy_H2_Efficiency"]
        mcp_book = self.metrics["MCP_Optimized_H2_Efficiency"]
        
        _, legacy_eff, mcp_eff = self.get_hydrogen_efficiency_chasm()
        
        # Check the final efficiency values
        assert abs(legacy_eff[-1] - legacy_book) < 0.01
        assert abs(mcp_eff[-1] - mcp_book) < 0.01
        return legacy_book, mcp_book

    def prove_transoceanic_drain(self):
        """
        Verifies the Transoceanic Drain metrics from Figure 7.2.
        """
        legacy_retained_book = self.metrics["Transoceanic_Drain_Legacy"]
        mcp_retained_book = self.metrics["Transoceanic_Drain_MCP_Optimized"]
        protocol_dividend_book = self.metrics["Transoceanic_Drain_Protocol_Dividend"]

        _, legacy_retained, mcp_retained = self.get_transoceanic_drain_data()

        # Check the final retained energy values
        assert abs(legacy_retained[-1] - legacy_retained_book) < 0.01
        assert abs(mcp_retained[-1] - mcp_retained_book) < 0.01
        assert abs((mcp_retained[-1] - legacy_retained[-1]) - protocol_dividend_book) < 0.01
        return legacy_retained_book, mcp_retained_book, protocol_dividend_book
