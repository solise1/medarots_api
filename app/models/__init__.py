# ruff: noqa

"""
Global list of tables to facilitate migrations. Ruff
is disabled at the file-level to keep things tidier.
"""

from .designer import Designer
from .medal import Medal
from .medapart import Medapart
from .medarot import Medarot

from .m2core.action import Action
from .m2core.attribute import Attribute
from .m2core.medal import Medal
from .m2core.medapart import MedapartArm, MedapartHead, MedapartLegs
from .m2core.medarot import Medarot
