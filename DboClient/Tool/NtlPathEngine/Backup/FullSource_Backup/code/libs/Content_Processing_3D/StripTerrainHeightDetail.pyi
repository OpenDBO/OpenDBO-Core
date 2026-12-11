# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/StripTerrainHeightDetail.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/StripTerrainHeightDetail.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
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
