# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/CutExternalShape.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/CutExternalShape.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# **********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
# **********************************************************************

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)

cExternalShapeInfo = object  # forward declaration (python: "what is a forward declaration")
iFaceIsOnTerrainCallBack = object  # forward declaration (python: "what is a forward declaration")

bool
def CutExternalShape(mesh, shape, faceIsOnTerrainCallBack): ...
