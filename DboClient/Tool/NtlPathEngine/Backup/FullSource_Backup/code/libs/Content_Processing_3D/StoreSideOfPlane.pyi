# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/StoreSideOfPlane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/StoreSideOfPlane.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)

#inline void
#StoreSideOfPlane(cBitVector& bitVector, tSigned32 startPosition, tSigned32 index, eSideOfPlane side)
#{
#    bitVector.setBit(startPosition + index * 2, side == IN_FRONT);
#    bitVector.setBit(startPosition + index * 2 + 1, side == BEHIND);
#}
void: "inline" = None
def StoreSideOfPlane(bitVector, side):
    bitVector.push_back(side == IN_FRONT)
    bitVector.push_back(side == BEHIND)
eSideOfPlane: "inline" = None
def RetrieveSideOfPlane(bitVector, startPosition, index):
    if bitVector[startPosition + index * 2]:
        return IN_FRONT
    if bitVector[startPosition + index * 2 + 1]:
        return BEHIND
    return ON_PLANE
