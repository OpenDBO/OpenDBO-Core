# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh3D/interface/DrawLineOnGround.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh3D/interface/DrawLineOnGround.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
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

from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D_Iterators import *  # noqa: F403 (it is fine)

iPointLike = object  # forward declaration (python: "what is a forward declaration")
cVector2F = object  # forward declaration (python: "what is a forward declaration")
iRender3DLinesCallBack = object  # forward declaration (python: "what is a forward declaration")

void
def DrawLineOnGround(f, line, spinThroughSide, target, endP, origin, callBack): ...

void
def DrawLineOnGround(f, line, spinThroughSide, origin, connectsToPrevious, callBack): ...
