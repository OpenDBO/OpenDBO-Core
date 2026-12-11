# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLVisualLogic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLVisualLogic.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLVisualLogic.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2008. 11. 21
# Abstract		: simulation logic.h
#
# Desc         :
#

# #ifndef __NTL_SLVISUALLOGIC_H__  (preprocessor? i barely know her)
__NTL_SLVISUALLOGIC_H__ = True

from NtlSLDef import *  # noqa: F403 (it is fine)

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

def Logic_SkillUseVisualEffect(pActor, hSkillSerialId) -> None: ...

def Logic_VisualAttackSelect(hSerialId) -> None: ...

# #endif
