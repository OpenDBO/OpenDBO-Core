# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPalette.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPalette.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLPalette.h
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2008. 3. 13
# Abstract		: Presentation layer palette info
#
# Desc          : Dbo에서 쓰이는 팔레트 정보를 가지고 있다

# #ifndef __NTL_PLPALETTE_H__  (preprocessor? i barely know her)
__NTL_PLPALETTE_H__ = True

dEMBLEM_PALETTE_COUNT = 32
dPALETTE_EMBLEM_ELEMENT_NAME = "Emblem/element"


dINVALID_EMBLEM_PALETTE_INDEX = (0xff)
dINVALID_DOGI_PALETTE_INDEX = (0xff)


class ePaletteType(IntEnum):
    PALETTETYPE_EMBLEM = auto()
    PALETTETYPE_DOGI = auto()

    NUM_PALETTE = auto()

class eLOAD_RESULT(IntEnum):
    LOAD_RESULT_OK = auto()

    LOAD_RESULT_FAIL_LOAD_FILE = auto()  #/< 파일을 읽지 못했다
    LOAD_RESULT_NOT_EXIST_PALETTE = auto()  #/< 해당 팔레트가 없다
    LOAD_RESULT_LESS_ELEMENT_COUNT = auto()  #/< 팔레트의 구성 갯수가 dEMBLEM_PALETTE_COUNT보다 작다
    LOAD_RESULT_MORE_ELEMENT_COUNT = auto()  #/< 팔레트의 구성 갯수가 dEMBLEM_PALETTE_COUNT보다 많다

class CNtlPLPalette:
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlPLPalette":
        return m_pInstance

    def __init__(self): ...
    def __del__(self): ...

    def CreateInstance(self) -> "VOID": ...
    def DestoryInstance(self) -> "VOID": ...

    def GetColor(self, eType, uiColorIndex) -> "COLORREF": ...
    def GetIndex(self, eType, pColor) -> "RwUInt8": ...

    #/< 팔레트를 다시 읽어들이는 개발용 함수
    #/< 절대로! 실제 게임에서 외부 데이터를 읽어 사용하지 말자.
    #/< 팔레트 관련 담당자가 팔레트만 바꾸고 관련 GUI 등이 바뀌지 않을 위험이 있다
    def LoadPalette_forDeveloper(self) -> "eLOAD_RESULT": ...

    # protected:  (we are all consenting adults here)
    def InitEmblemPalette(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CNtlPLPalette" = None

    self.m_aEmblemColorPalette = [None] * dEMBLEM_PALETTE_COUNT  # was COLORREF[dEMBLEM_PALETTE_COUNT]

def GetNtlPLPalette(arg0) -> "CNtlPLPalette":
    return CNtlPLPalette.GetInstance()

# #endif
