import pytest
from recycling_rewards import reward_points, collection_accepted, slot_status

# Initial test cases
def test_below_minimum_weight():
    assert reward_points("paper", 3, False) == 0

def test_collection_accepted():
    assert collection_accepted(20, 2, False) is True

# Comprehensive test cases for 100% code and branch coverage
def test_reward_points_unknown_material():
    with pytest.raises(ValueError, match="unknown material"):
        reward_points("glass", 10, False)

def test_reward_points_invalid_negative_weight():
    with pytest.raises(ValueError, match="invalid weight"):
        reward_points("paper", -1, False)

def test_reward_points_bonus_non_metal():
    assert reward_points("paper", 10, True) == 36

def test_reward_points_bonus_with_metal():
    assert reward_points("metal", 5, True) == 36

def test_reward_points_no_bonus():
    assert reward_points("plastic", 8, False) == 30

def test_reward_points_extra_zero_or_negative():
    assert reward_points("metal", 2, False) == 0

def test_reward_points_metal_extra_over_20():
    assert reward_points("metal", 25, False) == 414

def test_reward_points_non_metal_extra_over_20():
    assert reward_points("plastic", 25, False) == 220

def test_collection_accepted_hazardous_valid():
    assert collection_accepted(4, 1, True) is True

def test_collection_accepted_hazardous_invalid():
    assert collection_accepted(6, 1, True) is False

def test_collection_accepted_overweight():
    assert collection_accepted(55, 1, False) is False

def test_collection_accepted_non_hazardous_valid_bags():
    assert collection_accepted(30, 2, False) is True

def test_collection_accepted_non_hazardous_excess_bags():
    assert collection_accepted(30, 5, False) is False

def test_slot_status_morning_holiday_open():
    assert slot_status(40, is_morning=True, is_holiday=True) == "open"

def test_slot_status_evening_non_holiday_late():
    assert slot_status(0, is_morning=False, is_holiday=False) == "late"

def test_slot_status_missed():
    assert slot_status(-20, is_morning=False, is_holiday=False) == "missed"

def test_slot_status_morning_non_holiday_open():
    assert slot_status(20, is_morning=True, is_holiday=False) == "open"

def test_slot_status_evening_holiday_open():
    assert slot_status(25, is_morning=False, is_holiday=True) == "open"
