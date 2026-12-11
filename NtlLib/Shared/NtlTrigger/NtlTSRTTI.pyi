# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSRTTI.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSRTTI.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSRTTI_H_  (preprocessor? i barely know her)
_NTL_TSRTTI_H_ = True


#
# Runtime type infomation


#////////////////////////////////////////////////////////////////////////


NTL_TS_DECLARE_RTTI = True
\
RTTI: "CNtlTSRTTI" = None
\
def GetRTTI() -> "CNtlTSRTTI":
    return RTTI
def GetClassName() -> "char":
    return GetRTTI().GetClassName()
def IsSameClass(clVal) -> "bool":
    return GetRTTI().IsSameClass( clVal )
def IsDerivedClass(clVal) -> "bool":
    return GetRTTI().IsDerivedClass( clVal )
def IsDerivedClass(strClassName) -> "bool":
    return GetRTTI().IsDerivedClass( strClassName )


NTL_TS_IMPLEMENT_RTTI_ROOT = lambda  classname : None
def RTTI(self, classname) -> "CNtlTSRTTI": ...


NTL_TS_IMPLEMENT_RTTI = lambda  classname, baseclassname : None
def RTTI(self, classname, RTTI) -> "CNtlTSRTTI": ...


#////////////////////////////////////////////////////////////////////////


class CNtlTSRTTI:
    # Member variables
    # private:  (we are all consenting adults here)

    # 클래스의 이름에 대한 멤버 변수를 const char* 로 사용해서
    # 생성자를 통해 넘겨받은 문자열의 포인터를 그대로 저장해도 상관없는
    # 이유는 외부에서 넘겨 받는 클래스 이름이 전역 변수로 저장되므로
    # 단지 해당 문자열의 포인터를 멤버변수로 저장하는 것이 메모리
    # 절약 차원에서 이점이 있다.

    self.m_pClassName: "char" = None

    self.m_pBaseRTTI: "CNtlTSRTTI" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pClassName, pBaseRTTI): ...


    # 멤버 함수.
    # public:  (we are all consenting adults here)
    def GetClassName(self) -> "char": ...

    def IsSameClass(self, clVal) -> "bool": ...

    def IsDerivedClass(self, clVal) -> "bool": ...

    def IsDerivedClass(self, strClassName) -> "bool": ...


from NtlTSRTTI import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////


# #endif
