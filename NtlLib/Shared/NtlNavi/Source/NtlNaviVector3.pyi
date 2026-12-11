# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviVector3.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviVector3.h` (247 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////
#
# Vector3 클래스
#
# \file		NtlNaviVector3.h
# \author		Jeong Ho, Rho
#////////////////////////////////////////////////////////////////////////


# #ifndef _TX_NAVI_VECTOR3_H_  (preprocessor? i barely know her)
_TX_NAVI_VECTOR3_H_ = True


class CNtlNaviVector3:
    # protected:  (we are all consenting adults here)

    self.m_fElem = [None] * 3  # was float[3]


    # public:  (we are all consenting adults here)

    def __init__(self, bZero=False): ...

    def __init__(self, v3Val): ...

    def __init__(self, fX, fY, fZ): ...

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


    def GetXYZ(self, fX, fY, fZ) -> None: ...


    def GetElem(self, nIdx) -> "float": ...

    def GetElem(self, nIdx) -> "float": ...


    def SetElem(self, fVal) -> None: ...

    def SetElem(self, nIdx, fVal) -> None: ...

    def SetElem(self, v3Val) -> None: ...

    def SetElem(self, fX, fY, fZ) -> None: ...

    def SetElem(self, pfVal) -> None: ...


    # 멤버 함수.
    # public:  (we are all consenting adults here)

    # 벡터의 모든 요소들을 무효화한다.

    def MakeInvalid(self) -> None: ...


    # 벡터를 단위 벡터로 만든다.

    def MakeUnitX(self) -> None: ...

    def MakeUnitY(self) -> None: ...

    def MakeUnitZ(self) -> None: ...


    # 영 벡터로 만든다.

    def MakeZero(self) -> None: ...


    # 정규화.

    def GetNormalize(self) -> "CNtlNaviVector3": ...

    def MakeNormalize(self) -> None: ...


    # 두 벡터를 이용하여 자신을 선형 보간 < T = V1 + t * ( V2 - V1 ) > 한다.

    def MakeLerp(self, v3Val1, v3Val2, t) -> None: ...


    # 길이.
    def GetLength(self) -> "float": ...


    # 길이의 제곱.

    def GetLengthSquared(self) -> "float": ...


    # 내적.

    def GetDot(self, v3Val) -> "float": ...


    # 외적 < R = T ^ V >.

    def GetCross(self, v3Val) -> "CNtlNaviVector3": ...

    def MakeCross(self, v3Val) -> None: ...


    # 부피.

    def GetVolume(self) -> "float": ...


    # 자신과 주어진 값(파라미터) 간의 거리.

    def GetDistance(self, v3Val) -> "float": ...


    # 자신과 주어진 값(파라미터) 간의 거리의 제곱.

    def GetDistanceSquared(self, v3Val) -> "float": ...


    # 연산자.
    # public:  (we are all consenting adults here)

    # 할당 연산자.

    inline CNtlNaviVector3& operator = ( const CNtlNaviVector3& v3Val )


    # 멤버 접근 연산자.

    def __operator__5b_5d__(self, nIdx) -> "float": ...

    def __operator__5b_5d__(self, nIdx) -> "float": ...


    def __operator___(self, nIdx) -> "float": ...

    def __operator___(self, nIdx) -> "float": ...


    # 비교 연산자.

    inline bool operator == ( const CNtlNaviVector3& v3Val ) const

    inline bool operator != ( const CNtlNaviVector3& v3Val ) const


    # 산술 연산자.

    def __operator__2d__(self) -> "CNtlNaviVector3": ...


    def __operator__2a__(self, fVal) -> "CNtlNaviVector3": ...

    def __operator__2a__(self, v3Val) -> "CNtlNaviVector3": ...

    def __operator__2f__(self, fVal) -> "CNtlNaviVector3": ...

    def __operator__2f__(self, v3Val) -> "CNtlNaviVector3": ...

    def __operator__2b__(self, v3Val) -> "CNtlNaviVector3": ...

    def __operator__2d__(self, v3Val) -> "CNtlNaviVector3": ...


    # 산술 갱신 연산자.

    inline CNtlNaviVector3& operator *= ( float fVal )

    inline CNtlNaviVector3& operator *= ( const CNtlNaviVector3& v3Val )

    inline CNtlNaviVector3& operator /= ( float fVal )

    inline CNtlNaviVector3& operator /= ( const CNtlNaviVector3& v3Val )


    inline CNtlNaviVector3& operator += ( const CNtlNaviVector3& v3Val )

    inline CNtlNaviVector3& operator -= ( const CNtlNaviVector3& v3Val )


    # 형변환 연산자.

    def __operator__66_6c_6f_61_74_2a__(self): ...

    inline operator const float* const


    # 내적 연산자.

    def __operator__7c__(self, v3Val) -> "float": ...


    # 외적 연산자.

    def __operator__5e__(self, v3Val) -> "CNtlNaviVector3": ...


    # 내적 갱신 연산자 < T = T * (T | V) >.

    inline CNtlNaviVector3& operator |= ( const CNtlNaviVector3& v3Val )


    # 외적 갱신 연산자 < T = T ^ V >.

    inline CNtlNaviVector3& operator ^= ( const CNtlNaviVector3& v3Val )


    # Friend 처리 연산자.

    def __operator__2a__(self, fVal1, v3Val2) -> "friend CNtlNaviVector3": ...

    def __operator__2f__(self, fVal1, v3Val2) -> "friend CNtlNaviVector3": ...


    # 내부 구현.
    # protected:  (we are all consenting adults here)

    def CompareArrays(self, v3Val) -> "int": ...


from NtlNaviVector3 import *  # noqa: F403 (it is fine)


# #endif
