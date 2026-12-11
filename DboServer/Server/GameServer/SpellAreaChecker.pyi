# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SpellAreaChecker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SpellAreaChecker.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_SPELL_AREA_CHECKER__  (preprocessor? i barely know her)
__DBOG_SPELL_AREA_CHECKER__ = True


from NtlVector import *  # noqa: F403 (it is fine)

CSpawnObject = object  # forward declaration (python: "what is a forward declaration")

class CSpellAreaChecker:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self) -> "bool": ...

    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def PrepareForSelection(self, pCaster, pAppointTarget, byApplyRangeType, fApplyAreaSize1, fApplyAreaSize2) -> "bool": ...

    def PrepareForChecking(self, pCaster, pAppointTarget, byApplyRangeType, fApplyAreaSize1, fApplyAreaSize2) -> "bool": ...

    def IsObjectInApplyRange(self, pObject, pfSquaredLength) -> "bool": ...

    # protected:  (we are all consenting adults here)

    def Prepare(self, pCaster, pAppointTarget, byApplyRangeType, fApplyAreaSize1, fApplyAreaSize2) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.APPLY_RANGE_BUFFER_IN_METERS = 8.0

    # private:  (we are all consenting adults here)

    self.m_byApplyRangeType: "BYTE" = None
    self.m_hAppointTarget: "HOBJECT" = None
    self.m_vAppointTargetLoc: "CNtlVector" = None
    self.m_fRadius: "float" = None
    self.m_vFrontDirFromPivot: "CNtlVector" = None
    self.m_vLeftDirFromPivot: "CNtlVector" = None
    self.m_vRightDirFromPivot: "CNtlVector" = None
    self.m_vLeftWidthPoint: "CNtlVector" = None
    self.m_vRightWidthPoint: "CNtlVector" = None
    self.m_vLeftForwardPoint: "CNtlVector" = None
    self.m_vAppointTargetLoc_Donut: "CNtlVector" = None

    self.m_fRadius1: "float" = None
    self.m_fRadius2: "float" = None

    self.m_vPivot: "CNtlVector" = None
    self.m_vHeading: "CNtlVector" = None
    self.m_fRadius_Fan: "float" = None
    self.m_fAngleInDegree: "float" = None



# #endif
