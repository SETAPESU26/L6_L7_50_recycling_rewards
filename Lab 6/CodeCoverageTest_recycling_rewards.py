import pytest
from recycling_rewards import reward_points, collection_accepted, slot_status

# Starter tests
def test_below_minimum_weight():
    assert reward_points("paper", 3, False) == 0

def test_collection_accepted():
    assert collection_accepted(20, 2, False) is True

# Tests designed to achieve 100% line coverage across all functions
def test_reward_points_unknown_material():
    with pytest.raises(ValueError, match="unknown material"):
        reward_points("glass", 10, False)

def test_reward_points_invalid_weight():
    with pytest.raises(ValueError, match="invalid weight"):
        reward_points("paper", -1, False)

def test_reward_points_paper_with_bonus():
    # Executes bonus deduction and non-metal base rate
    assert reward_points("paper", 10, True) == 36

def test_reward_points_metal_large_weight():
    # Executes metal rate and extra > 20 metal bonus rate
    assert reward_points("metal", 25, False) == 414

def test_collection_accepted_hazardous():
    # Executes hazardous branch
    assert collection_accepted(4, 1, True) is True

def test_collection_accepted_overweight():
    # Executes weight > 50 branch
    assert collection_accepted(55, 1, False) is False

def test_collection_accepted_bags():
    # Executes bag check branch
    assert collection_accepted(20, 5, False) is False

def test_slot_status_morning_holiday_open():
    # Executes morning, holiday, and open status lines
    assert slot_status(40, is_morning=True, is_holiday=True) == "open"

def test_slot_status_evening_late():
    # Executes evening and late status lines
    assert slot_status(0, is_morning=False, is_holiday=False) == "late"

def test_slot_status_missed():
    # Executes missed status line
    assert slot_status(-20, is_morning=False, is_holiday=False) == "missed"
