# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/interface/Mesh2DPersistence.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/interface/Mesh2DPersistence.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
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

from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)

cInternalPosition = object  # forward declaration (python: "what is a forward declaration")

def EdgeFromString(mesh, str, result) -> None: ...
def FaceFromString(mesh, str, result) -> None: ...
def EntryInfoFromString(mesh, str, e, fromVertex) -> None: ...
def ExitInfoFromString(mesh, str, e, toVertex) -> None: ...

def PositionToString(p) -> "str": ...
def PositionFromString(mesh, str) -> "cInternalPosition": ...
