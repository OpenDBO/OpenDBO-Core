# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/ActorPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/ActorPane.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CActorPane

class CActorPane(CWnd):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    self.m_uiSerialId: "UINT" = None
    self.m_fPosX: "FLOAT" = None
    self.m_fPosY: "FLOAT" = None
    self.m_fPosZ: "FLOAT" = None

    self.m_PropGrid: "CPropertyGrid" = None
    self.m_pActorHandleItem: "CPropertyGridItem" = None
    self.m_pActorPositionItem: "CPropertyGridItem" = None

    self.m_pHandle: "CPropertyGridItemNumber" = None
    self.m_pPosX: "CPropertyGridItemDouble" = None
    self.m_pPosY: "CPropertyGridItemDouble" = None
    self.m_pPosZ: "CPropertyGridItemDouble" = None

    def SetActiveActor(self, uiSerialId) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
