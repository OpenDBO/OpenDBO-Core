# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/GetOriginAndNormal.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/GetOriginAndNormal.cpp` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from GetOriginAndNormal import *  # noqa: F403 (it is fine)
from tMesh_Simple3D import *  # noqa: F403 (it is fine)
from Plane import *  # noqa: F403 (it is fine)
from DynamicPoint3 import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)

void
def GetOriginAndNormal(f, result):
    e = tMesh_Simple3D.beginEdge(f)
    result._origin = GetVertexPoint3(e)
    axis1 = GetVertexPoint3(e.next()) - result._origin
    axis2 = GetVertexPoint3(e.prev()) - result._origin
    cDynamicPoint3(axis2).crossProduct(axis1, result._normal)
    result._normal.fastNormalise()
