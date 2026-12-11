# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/RemoveInlineExternalVertices.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/RemoveInlineExternalVertices.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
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

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)

class iFacesCanBeJoinedCallBack:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass  # TODO(snake): port the rest of this
    @abstractmethod
    def facesCanBeJoined(self, e) -> "bool": ...

def RemoveInlineExternalVertices(mesh, horizontalThreshold, verticalThreshold, facesCallBack) -> None: ...
