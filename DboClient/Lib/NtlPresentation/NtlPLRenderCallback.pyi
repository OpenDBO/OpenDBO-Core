# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLRenderCallback.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLRenderCallback.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLRenderCallback.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 06
# Abstract		: Presentation render callback
#
# Desc         : renderware rendering callback 관한 함수.
#

# #ifndef __NTL_PLRENDERCALLBACK_H__  (preprocessor? i barely know her)
__NTL_PLRENDERCALLBACK_H__ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rppvs  # surely this is on PyPI

# #ifndef dNTL_WORLD_CULLING_NEW
# RpWorldSector*	NtlWorldSectorCullingCallback(RpWorldSector *pWorldSector, void *data);
# #endif

def NtlWorldSectorAtomicCallback(pWorldSector, data) -> "RpWorldSector": ...
def NtlWorldSectorRenderCallback(pWorldSector, data) -> "RpWorldSector": ...

# 인도어 : TEST
def NtlWorldSectorRenderCallBack_PVSBBox(worldSector) -> "RpWorldSector": ...
def NtlWorldSectorRenderCallBack_PVSWire(worldSector) -> "RpWorldSector": ...
def NtlWorldSectorRenderCallBack_PVS(worldSector) -> "RpWorldSector": ...

# #endif
