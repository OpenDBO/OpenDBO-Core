# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/FacingDirection.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/FacingDirection.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from tMesh_Simple3D_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)

eSide
def FacingDirection(f): ...
