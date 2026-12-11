# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEmblemMaker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEmblemMaker.h` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLEmblemMaker.h
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2008. 3. 4
# Abstract		: Presentation layer emblem maker
#
# Desc          : 길드 엠블렘을 생성/반환 한다
# 재료 텍스처 : 엠블렘을 만들기 위해 조합하는 로컬상의 텍스처

# #ifndef __NTL_PLEMBLEM_MAKER_H__  (preprocessor? i barely know her)
__NTL_PLEMBLEM_MAKER_H__ = True

from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLEmblemStuffList import *  # noqa: F403 (it is fine)


dPLEMBLEM_INVALID_FACTOR = (0xff)

dMAX_EMBLEM_TEXTURE_SIZE = (256)
dEMBLEM_TEXTURE_DEFAULT_SIZE = (64)


CNtlPLCameraRT = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sEmblemFactor:
    self.byTypeA: "RwUInt8" = None
    self.byTypeB: "RwUInt8" = None
    self.byTypeC: "RwUInt8" = None
    self.byTypeAColor: "RwUInt8" = None
    self.byTypeBColor: "RwUInt8" = None
    self.byTypeCColor: "RwUInt8" = None

    def __init__(self):
        super().__init__()  # was a C++ initializer list: byTypeA(dPLEMBLEM_INVALID_FACTOR)
        ,byTypeB(dPLEMBLEM_INVALID_FACTOR)
    ,byTypeC(dPLEMBLEM_INVALID_FACTOR)
    ,byTypeAColor(0)
    ,byTypeBColor(0)
    ,byTypeCColor(0)

class CNtlPLEmblemMaker:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sEmblemData:
        self.factor: "sEmblemFactor" = None
        self.pTexture: "RwTexture" = None

    MAP_TEXTURE = dict
    ITER_MAP_TEXTURE = dict.iterator

    MAP_RT_CAMERA = dict
    ITER_RT_CAMERA = dict.iterator

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlPLEmblemMaker":
        return m_pInstance



    def __init__(self): ...
    def __del__(self): ...

    def CreateInstance(self) -> "VOID": ...
    def DestoryInstance(self) -> "VOID": ...

    def DestoyEmblem(self, pcTextureName) -> "VOID": ...
    def DestoyEmblem(self, pTexture) -> "VOID": ...

    #/< 기존 텍스처를 반환, 없다면 새로 생성하여 반환
    #/< 주의 : 랜더링 타임에 이 함수가 호출되고 반환되는 RwTexture가 NULL이 아니면 뻑이 난다.
    #/<		이 함수의 내부에서 호출되는 Camera->CameraBeginUpdate는 현재 랜더링되고 있는
    #/<		Current Camera의 포인터를 변경하니 반드시 이 함수는 랜더링 이외의 타임에 호출한다.
    def CreateEmblem(self, pEmblemFactor, byEmblemSize=dEMBLEM_TEXTURE_DEFAULT_SIZE, pcBaseTextureName=None) -> "RwTexture": ...


    #/< 로컬상에 존재하는 엠블렘 재료 텍스처의 이름의 형태로 만들어서 반환한다
    def MakeEmblemResourceName(self, eType, byValue, pcOutBuffer, iBufferLength, byEmblemSize=dEMBLEM_TEXTURE_DEFAULT_SIZE) -> "VOID": ...

    def GetStuffList(self, eType) -> "MAP_STUFF": ...

    # protected:  (we are all consenting adults here)
    #/< 재료 텍스처의 인자로 만들어진 엠블렘 텍스처의 이름을 반환한다, 캐릭터 모델의 엠블렘은 유효하지 않다
    #/< Suffix : 접미사
    def MakeEmblemTextureName(self, pcOutBuffer, iBufferLength, pEmblemFactor, byEmblemSize, pcBaseTextureName) -> "VOID": ...

    def MakeEmblemImmidately(self, pEmblemFactor, pcEmblemName, byEmblemSize, pcBaseTextureName=None) -> "RwTexture": ...

    #/< 별도의 버퍼에 넘겨받은 텍스처를 그린다
    def RecoatEmblem(self, pTexture, byRed, byGreen, byBlue) -> "VOID": ...
    def CopyToTexture(self, pTexture) -> "RwTexture": ...

    #/< 텍스처 사이즈에 맞는 카메라 반환
    #/< 엠블렘에 쓸 텍스처의 사이즈가 아주 다양하지는 않을 것이기에 사이즈 별로
    #/< 카메라를 따로 만들어 텍스처를 찍는다
    def GetRTCamera(self, bySize) -> "CNtlPLCameraRT": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CNtlPLEmblemMaker" = None

    self.m_mapRTCamera: "MAP_RT_CAMERA" = None
    self.m_2dVertices = [None] * 4  # was RwIm2DVertex[4]
    self.m_mapTexture: "MAP_TEXTURE" = None

    self.m_pStuffList: "CNtlPLEmblemStuffList" = None

def GetEmblemMaker(arg0) -> "CNtlPLEmblemMaker":
    return CNtlPLEmblemMaker.GetInstance()

# #endif
