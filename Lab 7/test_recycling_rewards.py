from hypothesis import given, strategies as st
from recycling_rewards import parse_collection, weight_average, net_points

# Fuzz testing with Hypothesis to ensure robustness against malformed/unexpected inputs
@given(st.text() | st.none())
def test_parse_collection_no_crash(s):
    try:
        parse_collection(s)
    except Exception as e:
        assert False, f"parse_collection crashed with: {e}"

@given(st.text() | st.none())
def test_weight_average_no_crash(s):
    try:
        weight_average(s)
    except Exception as e:
        assert False, f"weight_average crashed with: {e}"

@given(st.text() | st.none())
def test_net_points_no_crash(s):
    try:
        net_points(s)
    except Exception as e:
        assert False, f"net_points crashed with: {e}"

# Functional unit tests for valid inputs
def test_valid_parse_collection():
    assert parse_collection("paper:12") == ("Paper", 12.0)
    assert parse_collection("  metal : 5.5  ") == ("Metal", 5.5)

def test_valid_weight_average():
    assert weight_average("5,12,20") == 12
    assert weight_average(" 10 , 20 , 30 ") == 20

def test_valid_net_points():
    assert net_points("80|10") == 150.0
    assert net_points("10|50") == 0.0
