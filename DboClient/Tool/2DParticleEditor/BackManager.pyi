# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/BackManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/BackManager.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __BACK_MANAGER_H__  (preprocessor? i barely know her)
__BACK_MANAGER_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)

# Filename Buffer
dBACKGROUND_TEX_NAME_BUFFER = 1024

#
# \brief Background manager
class CBackManager:
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def GetInstance(self) -> "CBackManager":
        instance: "CBackManager" = None
        return &instance

    # Load
    def LoadBack(self, texname, nOffsetX, nOffsetY) -> None: ...

    # BackName
    def GetBackName(self) -> "TCHAR": ...

    # Render
    def Render(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    # Texture Back
    self.m_TexBack: "gui.CTexture" = None
    self.m_SnapBack: "PlaneSnapShot" = None

    # Texture Back filename
    self.m_tcBackName = [None] * dBACKGROUND_TEX_NAME_BUFFER  # was TCHAR[dBACKGROUND_TEX_NAME_BUFFER]

def GetBackManager() -> "CBackManager":
    return CBackManager.GetInstance()

# #endif
