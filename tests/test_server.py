"""Unit tests for AQX Logistics Official 23-Corridor MCP Server."""
import server


def test_23_corridors_rates():
    res = server.list_corridor_rates()
    assert isinstance(res, dict)
    assert server.CORRIDORS["united kingdom"]["rate_consolidated"] == 8.50
    assert server.CORRIDORS["saudi arabia"]["rate_consolidated"] == 8.50
    assert server.CORRIDORS["germany"]["rate_consolidated"] == 9.00
    assert server.CORRIDORS["india"]["rate_consolidated"] == 9.50
    assert server.CORRIDORS["canada"]["rate_consolidated"] == 10.50
    assert server.CORRIDORS["australia"]["rate_consolidated"] == 11.00
    assert server.CORRIDORS["singapore"]["rate_consolidated"] == 11.90


def test_calculate_shipping_rate_consolidated():
    quote = server.calculate_shipping_rate(destination_country="United Kingdom", actual_weight_kg=10.0)
    assert isinstance(quote, dict)


def test_store_forwarding_check():
    st = server.check_us_store_forwarding("RockAuto")
    assert isinstance(st, dict)
