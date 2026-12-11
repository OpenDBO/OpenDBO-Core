# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh3D/interface/GetClosestPointInFace.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh3D/interface/GetClosestPointInFace.h` (17 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Mesh3D.interface.tMesh_3D_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)

bool
def GetClosestPointInFace(f3D, p, closestP): ...
