# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropMaterialController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropMaterialController.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlWorldPropBaseTemplateEx import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

class CNtlWorldPropMaterialController(CNtlWorldPropBaseTemplateExField):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def UpdatePropertyPosInLoadedWorld(self, vPos) -> None: ...
    def UpdatePropertyPosInUnloadedWorld(self, vPos) -> None: ...

    def DeletePropertyPosInWorld(self, vPos) -> None: ...

    # private:  (we are all consenting adults here)
    MAP_MATERIAL = dict
    MAP_MATERIAL_IT = MAP_MATERIAL.iterator

    # material property map
    self.m_mapMaterial: "MAP_MATERIAL" = None

    # temporary
    self.m_cBTextureName = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    RwChar m_acDTextureName[dNTL_SPLAT_LAYER_NUM][rwTEXTUREBASENAMELENGTH]

    self.m_apbyAlphaBuffer = [None] * dNTL_SPLAT_LAYER_NUM  # was BYTE[dNTL_SPLAT_LAYER_NUM]
    self.m_pbyBuffer: "BYTE" = None
    self.m_NtlFieldProp: "sNTL_FIELD_PROP" = None

    # public:  (we are all consenting adults here)
    def LoadScript(self, pFileName) -> "RwBool": ...
    def SaveImage(self, pFileName) -> "RwBool": ...

    # private:  (we are all consenting adults here)  # m_mapMaterial Method
    def AddMaterial(self, pName, byMaterial) -> None: ...
    def GetMaterial(self, pName) -> "BYTE": ...

    # private:  (we are all consenting adults here)
    def CopyQuadBuffer(self, pQuadBuffer, iQuad, pBuffer) -> None: ...
    def CopyAlphaFromTexture(self, pBuffer, pTexture) -> None: ...
    def UpdatePropertyFromTemporary(self, vPos) -> None: ...
    def ClearTemporary(self) -> None: ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

class CNtlWorldPropMaterialController(CNtlWorldPropBaseTemplateExField, CNtlWorldFileMemAccessor):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def UpdatePropertyPosInLoadedWorld(self, vPos) -> None: ...
    def UpdatePropertyPosInUnloadedWorld(self, vPos) -> None: ...

    def DeletePropertyPosInWorld(self, vPos) -> None: ...

    # private:  (we are all consenting adults here)
    MAP_MATERIAL = dict
    MAP_MATERIAL_IT = MAP_MATERIAL.iterator

    # material property map
    self.m_mapMaterial: "MAP_MATERIAL" = None

    # temporary
    self.m_cBTextureName = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    RwChar m_acDTextureName[dNTL_SPLAT_LAYER_NUM][rwTEXTUREBASENAMELENGTH]

    self.m_apbyAlphaBuffer = [None] * dNTL_SPLAT_LAYER_NUM  # was BYTE[dNTL_SPLAT_LAYER_NUM]
    self.m_pbyBuffer: "BYTE" = None
    self.m_NtlFieldProp: "sNTL_FIELD_PROP" = None

    # public:  (we are all consenting adults here)
    def LoadScript(self, pFileName) -> "RwBool": ...
    def SaveImage(self, pFileName) -> "RwBool": ...

    # private:  (we are all consenting adults here)  # m_mapMaterial Method
    def AddMaterial(self, pName, byMaterial) -> None: ...
    def GetMaterial(self, pName) -> "BYTE": ...

    # private:  (we are all consenting adults here)
    def CopyQuadBuffer(self, pQuadBuffer, iQuad, pBuffer) -> None: ...
    def CopyAlphaFromTexture(self, pBuffer, pTexture) -> None: ...
    def UpdatePropertyFromTemporary(self, vPos) -> None: ...
    def ClearTemporary(self) -> None: ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
