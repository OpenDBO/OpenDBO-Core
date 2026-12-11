# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_texturemanager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_texturemanager.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_TEXTUREMANAGER_H__  (preprocessor? i barely know her)
__GUI_TEXTUREMANAGER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)

START_GUI

CTexture = object  # forward declaration (python: "what is a forward declaration")

class CTextureManager:
    # public:  (we are all consenting adults here)

    def GetSortSize(self, nSize) -> "int": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Initialize(self, arg1) -> "bool": ...
    def Terminate(self, arg1) -> "VOID": ...
    def CreateTexture(self, pFileName) -> "CTexture": ...
    def CreateTexture(self, nWidth, nHeight) -> "CTexture": ...
    def DeleteTexture(self, pTexture) -> "VOID": ...

    # private:  (we are all consenting adults here)

    # a wrapper holds one RenderWare reference, the gui owners are counted here (not with the RW refCount,
    # a reload on a cache hit could swap the RW texture and the last owner freed the wrapper too early)
    @dataclass  # was a struct
    class sTEXTURE_OWNER:
        self.strKey: "str" = None
        self.nRefCount: "int" = None

    self.m_nImtexNum: "int" = None
    dict m_mapTexture
    dict m_mapOwner

END_GUI

g_TextureMgr: "gui.CTextureManager" = None

# #endif
