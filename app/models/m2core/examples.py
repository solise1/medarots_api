# from .medal import
from .medapart_arm import Medapart2CoreBase as Arm
from .medapart_head import Medapart2CoreBase as Head
from .medapart_legs import Medapart2CoreBase as Legs

example_action_data = {
    "name": "Sword",
    "japanese": "ソード",
    "description": "Physical attack with no added effects.",
}

example_attribute_data = {}

example_head_data = {
    "medarot_2core_id": 1,
    "attribute_id": 1,
    "medapart_id": 1,
    "action_id": 1,
    "skill_id": 1,
    "male": True,
    "part_number": "BAT-11",
    "armor": 35,
    "success": 21,
    "power": 8,
    "pierce": True,
    "uses": 8,
}

example_right_arm_data = {
    "medarot_2core_id": 1,
    "attribute_id": 1,
    "medapart_id": 1,
    "action_id": 1,
    "skill_id": 1,
    "male": True,
    "part_number": "BAT-12",
    "armor": 30,
    "success": 28,
    "power": 3,
    "pierce": True,
    "charge": 14,
    "radiation": 8,
    "left": False,
}

example_left_arm_data = {
    "medarot_2core_id": 1,
    "attribute_id": 1,
    "medapart_id": 1,
    "action_id": 1,
    "skill_id": 1,
    "male": True,
    "part_number": "BAT-13",
    "armor": 30,
    "success": 14,
    "power": 5,
    "pierce": True,
    "charge": 18,
    "radiation": 10,
    "left": True,
}

example_legs_data = {
    "part_number": "BAT-14",
    "armor": 25,
    "propulsion": 67,
    "evasion": 48,
    "defense": 10,
    "proximity": 39,
    "remoteness": 16,
    "medarot_2core_id": 1,
    "attribute_id": 1,
    "medapart_id": 1,
    "leg_type_id": 1,
    "male": True,
}


def validate_all_examples():
    Head.model_validate(example_head_data)
    Arm.model_validate(example_right_arm_data)
    Arm.model_validate(example_left_arm_data)
    Legs.model_validate(example_legs_data)
