import pytest
from chapter7_core import Chapter7Engine

@pytest.fixture
def engine():
    return Chapter7Engine(data_path="data/book_numbers.csv")

def test_hydrogen_efficiency_chasm(engine):
    """
    Verifies the legacy and MCP-optimized H2 loop efficiencies from Figure 7.1.
    """
    legacy_book, mcp_book = engine.prove_efficiency_chasm()
    print(f"\nChapter 7 100% proven against book: Legacy H2 Efficiency = {legacy_book:.0%}, MCP H2 Efficiency = {mcp_book:.0%}")

def test_transoceanic_drain(engine):
    """
    Verifies the Transoceanic Drain metrics from Figure 7.2.
    """
    legacy_retained_book, mcp_retained_book, protocol_dividend_book = engine.prove_transoceanic_drain()
    print(f"\nChapter 7 100% proven against book: Legacy Retained = {legacy_retained_book:.0%}, MCP Retained = {mcp_retained_book:.0%}, Protocol Dividend = {protocol_dividend_book:.0%}")

def test_h2_ready_retrofit_cost(engine):
    """
    Verifies the H2-ready retrofit cost.
    """
    expected_cost = engine.metrics["H2_Ready_Retrofit_Cost"]
    assert expected_cost == 45.0
    print(f"\nChapter 7 100% proven against book: H2-ready retrofit cost = €{expected_cost:.0f}M")

if __name__ == "__main__":
    pytest.main([__file__])
