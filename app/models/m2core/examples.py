# from .medal import
from app.models.m2core.medapart_arm import M2CoreArmCreate as Arm
from app.models.m2core.medapart_head import M2CoreHeadCreate as Head
from app.models.m2core.medapart_legs import M2CoreLegsCreate as Legs

example_action_data = {
    "name": "Sword",
    "japanese": "ソード",
    "description": "Physical attack with no added effects.",
}

example_attribute_data = {}

example_head_data = {
    "part_number": "BAT-11",
    "armor": 35,
    "power": 8,
    "pierce": True,
    "success": 21,
    "uses": 8,
    "attribute_id": 1,
    "medarot_id": 1,
    "medapart_id": 1,
    "action_id": 1,
    "skill_id": 1,
}

example_right_arm_data = {
    "part_number": "BAT-12",
    "armor": 30,
    "power": 3,
    "pierce": True,
    "success": 28,
    "charge": 14,
    "radiation": 8,
    "left": False,
    "attribute_id": 1,
    "medarot_id": 1,
    "medapart_id": 1,
    "action_id": 1,
    "skill_id": 1,
}

example_left_arm_data = {
    "part_number": "BAT-13",
    "armor": 30,
    "power": 5,
    "pierce": True,
    "success": 14,
    "charge": 18,
    "radiation": 10,
    "left": True,
    "attribute_id": 1,
    "medarot_id": 1,
    "medapart_id": 1,
    "action_id": 1,
    "skill_id": 1,
}

example_legs_data = {
    "part_number": "BAT-14",
    "armor": 25,
    "propulsion": 67,
    "evasion": 48,
    "defense": 10,
    "proximity": 39,
    "remoteness": 16,
    "attribute_id": 1,
    "medarot_id": 1,
    "medapart_id": 1,
    "leg_type_id": 1,
}


def validate_all_examples():
    Head.model_validate(example_head_data)
    Arm.model_validate(example_right_arm_data)
    Arm.model_validate(example_left_arm_data)
    Legs.model_validate(example_legs_data)
