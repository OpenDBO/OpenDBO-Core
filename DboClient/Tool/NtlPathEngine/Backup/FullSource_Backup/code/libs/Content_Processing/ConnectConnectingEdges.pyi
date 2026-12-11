# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/ConnectConnectingEdges.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/ConnectConnectingEdges.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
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
void
def ConnectConnectingEdges(baseMesh, connectingEdges): ...
