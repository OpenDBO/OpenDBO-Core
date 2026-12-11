# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/MeshListCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/MeshListCtrl.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CMeshListCtrl
from VenusGridCtrl import *  # noqa: F403 (it is fine)

class CMeshListCtrl(CVenusGridCtrl):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_image: "CImageList" = None  #Must provide an imagelist

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def InitializeGrid(self) -> None: ...

    def RebuildMeshList(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
