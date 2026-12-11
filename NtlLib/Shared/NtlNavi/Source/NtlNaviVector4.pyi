# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviVector4.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviVector4.h` (199 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////
#
# Vector4 클래스
#
# \file		NtlNaviVector4.h
# \author		Jeong Ho, Rho
#////////////////////////////////////////////////////////////////////////


# #ifndef _TX_NAVI_VECTOR4_H_  (preprocessor? i barely know her)
_TX_NAVI_VECTOR4_H_ = True


class CNtlNaviVector4:
    # protected:  (we are all consenting adults here)

    self.m_fElem = [None] * 4  # was float[4]


    # public:  (we are all consenting adults here)

    def __init__(self, bZero=False): ...

    def __init__(self, v4Val): ...

    def __init__(self, fX, fY, fZ, fW): ...

    def __init__(self, pfVal): ...

    def __del__(self):
        return


    # public:  (we are all consenting adults here)

    def GetX(self) -> "float": ...

    def GetX(self) -> "float": ...


    def GetY(self) -> "float": ...

    def GetY(self) -> "float": ...


    def GetZ(self) -> "float": ...

    def GetZ(self) -> "float": ...


    def GetW(self) -> "float": ...

    def GetW(self) -> "float": ...


    def GetXYZW(self, fX, fY, fZ, fW) -> None: ...


    def GetElem(self, nIdx) -> "float": ...

    def GetElem(self, nIdx) -> "float": ...


    def SetElem(self, fVal) -> None: ...

    def SetElem(self, nIdx, fVal) -> None: ...

    def SetElem(self, v4Val) -> None: ...

    def SetElem(self, fX, fY, fZ, fW) -> None: ...

    def SetElem(self, pfVal) -> None: ...


    # 멤버 함수.
    # public:  (we are all consenting adults here)

    # 벡터의 모든 요소들을 무효화한다.

    def MakeInvalid(self) -> None: ...


    # 벡터를 단위 벡터로 만든다.

    def MakeUnitX(self) -> None: ...

    def MakeUnitY(self) -> None: ...

    def MakeUnitZ(self) -> None: ...

    def MakeUnitW(self) -> None: ...


    # 영 벡터로 만든다.

    def MakeZero(self) -> None: ...


    # 정규화.

    def GetNormalize(self) -> "CNtlNaviVector4": ...

    def MakeNormalize(self) -> None: ...


    # 길이.

    def GetLength(self) -> "float": ...


    # 길이의 제곱.

    def GetLengthSquared(self) -> "float": ...


    # 연산자.
    # public:  (we are all consenting adults here)

    # 할당 연산자.

    inline CNtlNaviVector4& operator = ( const CNtlNaviVector4& v4Val )


    # 멤버 접근 연산자.

    def __operator__5b_5d__(self, nIdx) -> "float": ...

    def __operator__5b_5d__(self, nIdx) -> "float": ...


    def __operator___(self, nIdx) -> "float": ...

    def __operator___(self, nIdx) -> "float": ...


    # 비교 연산자.

    inline bool operator == ( const CNtlNaviVector4& v4Val ) const

    inline bool operator != ( const CNtlNaviVector4& v4Val ) const


    # 산술 연산자.

    def __operator__2d__(self) -> "CNtlNaviVector4": ...


    def __operator__2a__(self, fVal) -> "CNtlNaviVector4": ...

    def __operator__2a__(self, v4Val) -> "CNtlNaviVector4": ...


    def __operator__2f__(self, fVal) -> "CNtlNaviVector4": ...

    def __operator__2f__(self, v4Val) -> "CNtlNaviVector4": ...


    def __operator__2b__(self, v4Val) -> "CNtlNaviVector4": ...

    def __operator__2d__(self, v4Val) -> "CNtlNaviVector4": ...


    # 산술 갱신 연산자.

    inline CNtlNaviVector4& operator *= ( float fVal )

    inline CNtlNaviVector4& operator *= ( const CNtlNaviVector4& v4Val )


    inline CNtlNaviVector4& operator /= ( float fVal )

    inline CNtlNaviVector4& operator /= ( const CNtlNaviVector4& v4Val )


    inline CNtlNaviVector4& operator += ( const CNtlNaviVector4& v4Val )

    inline CNtlNaviVector4& operator -= ( const CNtlNaviVector4& v4Val )


    # 형변환 연산자.

    def __operator__66_6c_6f_61_74_2a__(self): ...

    inline operator const float* const


    # 내부 구현.
    # protected:  (we are all consenting adults here)

    def CompareArrays(self, v4Val) -> "int": ...


from NtlNaviVector4 import *  # noqa: F403 (it is fine)


# #endif
