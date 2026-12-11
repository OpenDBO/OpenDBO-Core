# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/iFaceIsOnTerrainCallBack.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/iFaceIsOnTerrainCallBack.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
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

# #ifndef I_FACE_IS_ON_TERRAIN_CALL_BACK__INCLUDED  (preprocessor? i barely know her)
I_FACE_IS_ON_TERRAIN_CALL_BACK__INCLUDED = True

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)

class iFaceIsOnTerrainCallBack:
    # public:  (we are all consenting adults here)
    @abstractmethod
    def faceIsOnTerrain(self, f) -> "bool": ...

# #endif
