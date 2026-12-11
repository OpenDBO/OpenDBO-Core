# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLShoreLine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLShoreLine.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


import rwcore  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)


using dict
import map  # surely this is on PyPI


CNtlPLWaterProp = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldSector = object  # forward declaration (python: "what is a forward declaration")
CNtlPLShoreLineProp = object  # forward declaration (python: "what is a forward declaration")
CShoreLineContainer = object  # forward declaration (python: "what is a forward declaration")


class CNtlPLShoreLine(CNtlPLEntity, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_Visible: "RwBool" = None
    #RwBool					m_PVSCulled;
    self.m_SectorMidPos: "RwV3d" = None
    self.m_VertNum: "RwInt32" = None
    self.m_pVBOld: "RwIm3DVertex" = None
    self.m_pVBNew: "RwIm3DVertex" = None
    self.m_pShoreLineProp: "CNtlPLShoreLineProp" = None

    # script contents
    self.m_ShoreLineType: "RwInt32" = None
    self.m_pShoreLineContainer: "CShoreLineContainer" = None
    self.m_ScriptKeyName = [None] * 32  # was RwChar[32]

    # public:  (we are all consenting adults here)
    def SetProperty(self, pProperty) -> "RwBool": ...
    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...
    #virtual void	SetVisible(RwBool bVisible) { m_PVSCulled = !bVisible; }

    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def GetVB(self) -> "RwIm3DVertex":
        return m_pVBNew
    def GetVN(self) -> "RwInt32":
        return m_VertNum

    def Insert(self, pIm3DVertex, _Size, pScriptKeyName) -> "RwBool": ...
    def Delete(self, _IdxNum) -> "VOID": ...

    #VOID			Save(FILE* _pFile);
    #VOID			Load(FILE* _pFile);

    def IsValidShoreline(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def LoadFromFile(self, pFile) -> "RwBool": ...
    def SaveIntoFile(self, pFile) -> "RwBool": ...
    def SkipToFile(self, pFile) -> "RwInt32": ...

    def SaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None) -> "BYTE": ...
    def SkipToFileMem(self, pFileMem) -> "BYTE": ...
