# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/NormEnvMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/NormEnvMap.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from rtnormmap import *  # noqa: F403 (it is fine)
from rpnormmap import *  # noqa: F403 (it is fine)

FAST_MODE = True

#
# \ingroup ModelTool2
# \brief Normal Map과 Env Map을 생성, 적용하는 클래스
# \date 2006-06-28
# \author agebreak
class CNormEnvMap:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetEnableNormMap(self, pClump, bEnable) -> None: ...  #/< 노말맵, EnvMap을 적용한다.
    def SetNormMap(self, pMaterial, bEnable) -> None: ...  #/< 노말맵을 적용한다.
    def SetEnvMap(self, pMaterial, pTexture) -> None: ...  #/< EnvMap을 적용한다.
    def SetEnvMapShininess(self, pMaterial, fShininess) -> None: ...  #/< Shininess를 설정한다.

    # protected:  (we are all consenting adults here)
    def NormalMapTextureSpaceCreateFromTexture(self, texture, bumpness) -> "RwTexture": ...
    def NormalMapTextureSpaceCreateFromImage(self, image, rasterFlags, clamp, bumpness) -> "RwRaster": ...
    def IsAnim(self, pClump) -> "RwBool": ...  #/< Anim이 적용됐는지 안됐는지를 반환한다.
