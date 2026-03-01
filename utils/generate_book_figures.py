import matplotlib.pyplot as plt
import numpy as np
import os

def generate_figure_7_1():
    """
    Reproduces Figure 7.1: The Efficiency Chasm.
    """
    steps = ["Electrolysis", "Compression", "Transport", "Reconversion", "Delivery"]
    legacy_efficiency = [1.0, 0.85, 0.75, 0.5, 0.33]
    mcp_efficiency = [1.0, 0.9, 0.85, 0.7, 0.52]
    
    plt.figure(figsize=(10, 6))
    bar_width = 0.35
    index = np.arange(len(steps))
    
    plt.bar(index, legacy_efficiency, bar_width, label='Legacy H2 Loop (33%)', color='red', alpha=0.7)
    plt.bar(index + bar_width, mcp_efficiency, bar_width, label='MCP-Optimized Loop (52%)', color='blue', alpha=0.7)
    
    plt.xlabel('Step in the H2 Loop')
    plt.ylabel('Remaining Energy Units (Normalized)')
    plt.title('Figure 7.1: The Efficiency Chasm')
    plt.xticks(index + bar_width / 2, steps, rotation=45, ha='right')
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig('plots/hydrogen_efficiency_chasm.png')
    plt.close()

def generate_figure_7_2():
    """
    Reproduces Figure 7.2: The Transoceanic Drain.
    """
    stages = ["Wind Input", "Electrolysis", "Shipping", "Cracking", "Delivery"]
    legacy_retained = [1.0, 0.7, 0.5, 0.45, 0.42]
    mcp_retained = [1.0, 0.8, 0.65, 0.6, 0.58]
    
    plt.figure(figsize=(10, 6))
    plt.plot(stages, legacy_retained, color='cyan', marker='o', label='Legacy Drain (42%)')
    plt.plot(stages, mcp_retained, color='blue', marker='o', label='MCP-Optimized (58%)')
    plt.title('Figure 7.2: The Transoceanic Drain')
    plt.xlabel('Import Chain Stage')
    plt.ylabel('Energy Retained (Normalized)')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig('plots/molecular_arbitrage_equation.png')
    plt.close()

def generate_sovereign_molecule_projection():
    """
    Generates a projection of the Sovereign Molecule concept.
    """
    years = np.arange(2025, 2036)
    h2_cost_legacy = 10 * np.exp(-0.1 * (years - 2025)) + 2
    h2_cost_mcp = 10 * np.exp(-0.2 * (years - 2025)) + 1.5
    
    plt.figure(figsize=(10, 6))
    plt.plot(years, h2_cost_legacy, 'r--', label='Legacy H2 Cost')
    plt.plot(years, h2_cost_mcp, 'g-', label='Sovereign Molecule (MCP-Optimized) Cost')
    plt.title('2030 Sovereign Molecule Projection')
    plt.xlabel('Year')
    plt.ylabel('Levelized Cost of Hydrogen (€/kg)')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.savefig('plots/sovereign_molecule_projection.png')
    plt.close()

if __name__ == "__main__":
    os.makedirs('plots', exist_ok=True)
    generate_figure_7_1()
    generate_figure_7_2()
    generate_sovereign_molecule_projection()
    print("Chapter 7 figures generated successfully in plots/ directory.")
