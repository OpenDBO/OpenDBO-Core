# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Exporter_Common/Import.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Exporter_Common/Import.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.Import import *  # noqa: F403 (it is fine)
from Mesh3DWrapper import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cMesh import *  # noqa: F403 (it is fine)

iFaceVertexMesh*
def ConstructMesh3DWrapper(meshI):
    mesh = cMesh(meshI)
    return cMesh3DWrapper(mesh.ref3D(), mesh.getSurfaceTypesVector(), mesh.getSectionIDsVector(), mesh.getUserDataVector() )
