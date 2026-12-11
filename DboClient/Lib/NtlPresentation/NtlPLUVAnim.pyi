# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLUVAnim.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLUVAnim.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


#
# \ingroup NtlPresentation
# \brief UVAnim을 처리하는 클래스
# \date 2006-07-11
# \author agebreak
class CNtlPLUVAnim:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, szUVFileName) -> "RwBool": ...
    def SetClump(self, pClump) -> "RwBool": ...
    def Create(self, szUVFileName, pClump) -> "RwBool": ...  #/< UVAnim을 생성한다.
    def Destory(self) -> None: ...  #/< 할당된 메모리를 해제한다.
    def Update(self, fElapsedTime) -> None: ...  #/< UVAim을 Update한다.
    def SetUVAnimSpeed(self, fSpeed) -> None:  #/< UVAnim의 속도를 지정한다
        m_fUVAnimTime = fSpeed

    # protected:  (we are all consenting adults here)
    def UVAnimDictLoad(self, strFullName) -> "RtDict": ...  #/< *.uva 파일을 로드한다.

    # protected:  (we are all consenting adults here)
    self.m_pUvAnimDict: "RtDict" = None  #/< UVAnim dict 객체
    self.m_pAnimationMaterialList: "RwSList" = None  #/< UVAnim을 적용할 Material list
    self.m_fUVAnimTime: "RwReal" = None  #/< UVAnim Speed
