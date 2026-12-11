# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/interface/MeshCut_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/interface/MeshCut_Header.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

cMeshCut = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cHandleList  (duck typing has entered the chat)
tMeshCutSequence = cHandleList<cMeshCut>
tMeshCircuits = cHandleList<tMeshCutSequence>
