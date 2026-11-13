import pytest
from recycling_rewards import reward_points, collection_accepted, slot_status

# Initial starter tests
def test_below_minimum_weight():
    assert reward_points("paper", 3, False) == 0

def test_collection_accepted():
    assert collection_accepted(20, 2, False) is True

# Comprehensive branch coverage tests for reward_points
def test_reward_points_unknown_material():
    # Branch: material not in MIN_KG (True)
    with pytest.raises(ValueError, match="unknown material"):
        reward_points("glass", 10, False)

def test_reward_points_invalid_negative_weight():
    # Branch: weight_kg < 0 (True)
    with pytest.raises(ValueError, match="invalid weight"):
        reward_points("paper", -1, False)

def test_reward_points_bonus_non_metal():
    # Branch: has_bonus=True and material!="metal" (both True)
    # paper min: 5 - 1 = 4. weight 10 -> extra 6, rate 6 -> 36
    assert reward_points("paper", 10, True) == 36

def test_reward_points_bonus_with_metal():
    # Branch: has_bonus=True but material=="metal" (first True, second False)
    # metal min stays 2. weight 5 -> extra 3, rate 12 -> 36
    assert reward_points("metal", 5, True) == 36

def test_reward_points_no_bonus():
    # Branch: has_bonus=False
    # plastic min: 3. weight 8 -> extra 5, rate 6 -> 30
    assert reward_points("plastic", 8, False) == 30

def test_reward_points_extra_zero_or_negative():
    # Branch: extra <= 0 (True)
    assert reward_points("metal", 2, False) == 0

def test_reward_points_metal_extra_over_20():
    # Branch: extra > 20 (True) and material == "metal" (True)
    # metal min: 2. weight 25 -> extra 23 (>20). rate = 12 + 4 + 2 = 18 -> 23 * 18 = 414
    assert reward_points("metal", 25, False) == 414

def test_reward_points_non_metal_extra_over_20():
    # Branch: extra > 20 (True) but material != "metal" (False) [Covers branch 21 -> 23]
    # plastic min: 3. weight 25 -> extra 22 (>20). rate = 6 + 4 = 10 -> 22 * 10 = 220
    assert reward_points("plastic", 25, False) == 220


# Comprehensive branch coverage tests for collection_accepted
def test_collection_accepted_hazardous_valid():
    # Branch: is_hazardous=True, weight_kg <= 5 (True)
    assert collection_accepted(4, 1, True) is True

def test_collection_accepted_hazardous_invalid():
    # Branch: is_hazardous=True, weight_kg <= 5 (False)
    assert collection_accepted(6, 1, True) is False

def test_collection_accepted_overweight():
    # Branch: is_hazardous=False, weight_kg > 50 (True)
    assert collection_accepted(55, 1, False) is False

def test_collection_accepted_non_hazardous_valid_bags():
    # Branch: is_hazardous=False, weight_kg <= 50, bags <= 3 (True)
    assert collection_accepted(30, 2, False) is True

def test_collection_accepted_non_hazardous_excess_bags():
    # Branch: is_hazardous=False, weight_kg <= 50, bags <= 3 (False)
    assert collection_accepted(30, 5, False) is False


# Comprehensive branch coverage tests for slot_status
def test_slot_status_morning_holiday_open():
    # Branch: is_morning=True (cutoff=20), is_holiday=True (cutoff=35), minutes_left >= cutoff (True)
    assert slot_status(40, is_morning=True, is_holiday=True) == "open"

def test_slot_status_evening_non_holiday_late():
    # Branch: is_morning=False (cutoff=10), is_holiday=False (cutoff=10), minutes_left in [cutoff-15, cutoff)
    assert slot_status(0, is_morning=False, is_holiday=False) == "late"

def test_slot_status_missed():
    # Branch: minutes_left < cutoff - 15
    assert slot_status(-20, is_morning=False, is_holiday=False) == "missed"

def test_slot_status_morning_non_holiday_open():
    # Branch: is_morning=True (cutoff=20), is_holiday=False (cutoff=20), open
    assert slot_status(20, is_morning=True, is_holiday=False) == "open"

def test_slot_status_evening_holiday_open():
    # Branch: is_morning=False (cutoff=10), is_holiday=True (cutoff=25), open
    assert slot_status(25, is_morning=False, is_holiday=True) == "open"

