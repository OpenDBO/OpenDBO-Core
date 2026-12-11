# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/ConnectConnectingEdges_Exact.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/ConnectConnectingEdges_Exact.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cConnectingEdgeInfo = object  # forward declaration (python: "what is a forward declaration")

# baseMesh should have external faces stripped before calling this
# no errors are reported in case of failure by this version
void
def ConnectConnectingEdges_Exact(baseMesh, connectingEdges): ...
