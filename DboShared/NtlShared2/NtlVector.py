# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlVector.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlVector.cpp` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)


DegreeToRadian = lambda  degree : ((degree) * (NTL_PI / 180.0))
RadianToDegree = lambda  radian : ((radian) * (180.0 / NTL_PI))

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
def ZERO(self, f, f, f) -> "CNtlVector": ...
def UNIT_X(self, f, f, f) -> "CNtlVector": ...
def UNIT_Y(self, f, f, f) -> "CNtlVector": ...
def UNIT_MINUS_Y(self, f, f, f) -> "CNtlVector": ...
def UNIT_Z(self, f, f, f) -> "CNtlVector": ...
def INVALID(self, arg1, arg2, arg3) -> "CNtlVector": ...
def INVALID_XZ(self, arg1, f, arg3) -> "CNtlVector": ...
#-----------------------------------------------------------------------------------



def NormalizeV3D(pV1, pV2) -> None:
    l = sqrtf(pV1.x * pV1.x + pV1.y * pV1.y + pV1.z * pV1.z)

    pV2.x = pV1.x / l
    pV2.y = pV1.y / l
    pV2.z = pV1.z / l


def GetDirToDestLoc(outDir, targetLoc, selfLoc) -> None:
    CNtlVector vDir(targetLoc.x - selfLoc.x, 0, targetLoc.z - selfLoc.z)
    vDir.Normalize( vDir.Length() )

    outDir.x = vDir.x
    outDir.y = 0.0
    outDir.z = vDir.z

def GetMoveTargetDestLoc(outLoc, targetLoc, selfLoc) -> None:
    CNtlVector vNewPos(targetLoc.x - selfLoc.x, targetLoc.y - selfLoc.y, targetLoc.z - selfLoc.z)
    vNewPos.Normalize( vNewPos.Length() )

    outLoc.x = targetLoc.x - vNewPos.x
    outLoc.y = targetLoc.y - vNewPos.y
    outLoc.z = targetLoc.z - vNewPos.z
