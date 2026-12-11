# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/StripTerrainHeightDetail.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/StripTerrainHeightDetail.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from tMesh_Dynamic_Header import *  # noqa: F403 (it is fine)

cSourceDataLookup = object  # forward declaration (python: "what is a forward declaration")
cBSPVertices = object  # forward declaration (python: "what is a forward declaration")

void
def StripTerrainHeightDetail(mesh, vertices, numberOfTerrainLayers, lookup): ...
