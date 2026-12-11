# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/MiniMapManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/MiniMapManager.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature



dMM_PROP_MOB = 0x00000001
dMM_PROP_NPC = 0x00000002
dMM_PROP_TRIGGER = 0x00000004


class CMiniMapManager:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self, arg1) -> "CMiniMapManager":
        g_MiniMapManager: "CMiniMapManager" = None
        return &g_MiniMapManager

    # private:  (we are all consenting adults here)
    self.m_TexSize: "RwInt32" = None
    self.m_CreateAll: "RwBool" = None
    self.m_IsCreating: "RwBool" = None
    self.m_MMProp: "DWORD" = None

    # public:  (we are all consenting adults here)
    def Create(self, FieldIdx) -> "RwBool": ...
    def CreateProp(self, FieldIdx) -> "RwBool": ...

    def IsCreating(self) -> "RwBool":
        return m_IsCreating

    def GetTexSize(self) -> "RwInt32":
        return m_TexSize
    def GetAllFields(self) -> "RwBool":
        return m_CreateAll

    def GetMMProp(self) -> "DWORD":
        return m_MMProp
    def SetMMProp(self, _MMProp) -> "VOID":
        m_MMProp = _MMProp

    # protected:  (we are all consenting adults here)
    def SaveMinimap(self, FieldIdx, uiLayer) -> None: ...
