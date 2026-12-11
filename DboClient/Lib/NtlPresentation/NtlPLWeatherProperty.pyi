# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWeatherProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWeatherProperty.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #pragma  once

from NtlPLProperty import *  # noqa: F403 (it is fine)
from NtlPLWeatherDefine import *  # noqa: F403 (it is fine)

class CNtlPLWeatherProperty(CNtlPLProperty):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pDoc, pNode) -> "RwBool": ...
    def Save(self, pDoc, pNode) -> "RwBool": ...

    #RwBool			LoadEmitter(CNtlXMLDoc *pDoc, IXMLDOMNode *pNode, SPLWeatherEmitter* pEmitter);
    #RwBool			LoadParticle(CNtlXMLDoc *pDoc, IXMLDOMNode *pNode, SPLWeatherEmitter* pEmitter);

    def SetSoundPath(self, pName) -> None:
        m_strSoundPath = pName
    def GetSoundPath(self) -> "RwChar":
        return m_strSoundPath.c_str()

    def SetTexturePath(self, pName) -> None:
        m_strTexturePath = pName
    def GetTexturePath(self) -> "RwChar":
        return m_strTexturePath.c_str()

    # public:  (we are all consenting adults here)
    EMITTER_MAP = dict
    EMITTER_MAP_IT = EMITTER_MAP.iterator
    self.m_mapEmitter: "EMITTER_MAP" = None

    # protected:  (we are all consenting adults here)
    self.m_strSoundPath: "str" = None
    self.m_strTexturePath: "str" = None
