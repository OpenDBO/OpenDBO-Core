# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviMatrix4.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviMatrix4.h` (275 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////
#
# Matrix4 클래스
# 왼손 좌표계, 행벡터를 기준으로 구현된 4 X 4 행렬.
#
# \file		NtlNaviMatrix4.h
# \author		Jeong Ho, Rho
#////////////////////////////////////////////////////////////////////////


# #ifndef _NTL_NAVI_MATRIX4_H_  (preprocessor? i barely know her)
_NTL_NAVI_MATRIX4_H_ = True


from NtlNaviVector4 import *  # noqa: F403 (it is fine)
from NtlNaviMatrix3 import *  # noqa: F403 (it is fine)



class CNtlNaviMatrix4:
    # protected:  (we are all consenting adults here)

    union
        m_fSAElem = [None] * 16  # was float[16]
        float m_fDAElem[4][4]


    # public:  (we are all consenting adults here)

    def __init__(self, bIdentity=False): ...

    def __init__(self, m3Val): ...

    def __init__(self, m3Rot, v3Trans): ...

    def __init__(self, m4Val): ...

    def __init__(self, v3ValX, v3ValY, v3ValZ): ...

    def __init__(self, v3ValX, v3ValY, v3ValZ, v3ValT): ...

    def __init__(self, v4ValX, v4ValY, v4ValZ): ...

    def __init__(self, v4ValX, v4ValY, v4ValZ, v4ValT): ...

    def __init__(self, f00, f01, f02, f03, f10, f11, f12, f13, f20, f21, f22, f23, f30, f31, f32, f33): ...

    def __init__(self, pfVal): ...


    # 소멸자.

    def __del__(self):
        return


    # 멤버 변수 접근.
    # public:  (we are all consenting adults here)

    # 기본 멤버 변수 접근 함수들.

    def GetElem(self, nIdx) -> "float": ...

    def GetElem(self, nRow, nCol) -> "float": ...


    def SetElem(self, nRow, nCol, fVal) -> None: ...

    def SetElem(self, m3Val) -> None: ...

    def SetElem(self, m3Rot, v3Trans) -> None: ...

    def SetElem(self, v3ValX, v3ValY, v3ValZ) -> None: ...

    def SetElem(self, v3ValX, v3ValY, v3ValZ, v3ValT) -> None: ...

    def SetElem(self, v4ValX, v4ValY, v4ValZ) -> None: ...

    def SetElem(self, v4ValX, v4ValY, v4ValZ, v4ValT) -> None: ...

    def SetElem(self, f00, f01, f02, f03, f10, f11, f12, f13, f20, f21, f22, f23, f30, f31, f32, f33) -> None: ...

    def SetElem(self, pfVal) -> None: ...


    # 행 벡터 접근 함수들.

    def GetRow(self, nRow) -> "CNtlNaviVector3": ...

    def GetRow(self, nRow) -> "CNtlNaviVector3": ...

    def GetRow(self, nRow, v3Val) -> None: ...


    def SetRow(self, nRow, v3Val) -> None: ...


    # 열 벡터 접근 함수들.

    def GetCol(self, nCol) -> "CNtlNaviVector3": ...

    def GetCol(self, nCol, v3Val) -> None: ...


    def SetCol(self, nCol, v3Val) -> None: ...


    # 멤버 함수.
    # public:  (we are all consenting adults here)

    # 행렬의 모든 요소들을 무효화한다.

    def MakeInvalid(self) -> None: ...


    # 영 행렬로 만든다.

    def MakeZero(self) -> None: ...


    # 단위 행렬로 만든다.

    def MakeIdentity(self) -> None: ...


    # 행렬값.

    def GetDet(self) -> "float": ...


    # 역행렬.

    def CanInverse(self) -> "bool": ...

    def GetInverse(self, m4Val) -> "float": ...

    def MakeInverse(self) -> "float": ...


    # 전치 행렬.

    def GetTranspose(self) -> "CNtlNaviMatrix4": ...

    def MakeTranspose(self) -> None: ...


    # 대각 성분.

    def GetTrace(self) -> "float": ...


    # 연산자.
    # public:  (we are all consenting adults here)

    # 할당 연산자.

    # CNtlNaviMatrix3 에 해당하는 요소만 재 설정한다.

    inline CNtlNaviMatrix4& operator = ( const CNtlNaviMatrix3& m3Val )

    inline CNtlNaviMatrix4& operator = ( const CNtlNaviMatrix4& m4Val )


    # 멤버 접근 연산자.

    def __operator__5b_5d__(self, nIdx) -> "float": ...

    def __operator__5b_5d__(self, nIdx) -> "float": ...


    def __operator___(self, nRow, nCol) -> "float": ...

    def __operator___(self, nRow, nCol) -> "float": ...


    # 비교 연산자.

    inline bool operator == ( const CNtlNaviMatrix4& m4Val ) const

    inline bool operator != ( const CNtlNaviMatrix4& m4Val ) const


    # 산술 연산자.

    def __operator__2d__(self) -> "CNtlNaviMatrix4": ...


    def __operator__2a__(self, fVal) -> "CNtlNaviMatrix4": ...

    def __operator__2f__(self, fVal) -> "CNtlNaviMatrix4": ...


    def __operator__2b__(self, m4Val) -> "CNtlNaviMatrix4": ...

    def __operator__2d__(self, m4Val) -> "CNtlNaviMatrix4": ...

    def __operator__2a__(self, m4Val) -> "CNtlNaviMatrix4": ...


    # 산술 반영 연산자.

    inline CNtlNaviMatrix4& operator *= ( float fVal )

    inline CNtlNaviMatrix4& operator /= ( float fVal )


    inline CNtlNaviMatrix4& operator += ( const CNtlNaviMatrix4& m4Val )

    inline CNtlNaviMatrix4& operator -= ( const CNtlNaviMatrix4& m4Val )

    inline CNtlNaviMatrix4& operator *= ( const CNtlNaviMatrix4& m4Val )


    # 형변환 연산자.

    def CNtlNaviMatrix3(self) -> "operator": ...

    def __operator__66_6c_6f_61_74_2a__(self): ...

    inline operator const float* const


    # Friend 처리 연산자.

    def __operator__2a__(self, fVal1, m4Val2) -> "friend CNtlNaviMatrix4": ...

    def __operator__2f__(self, fVal1, m4Val2) -> "friend CNtlNaviMatrix4": ...


    def __operator__2a__(self, v4Val1, m4Val2) -> "friend CNtlNaviVector4": ...

    def __operator__2a__(self, m4Val1, v4Val2) -> "friend CNtlNaviVector4": ...


    # 내부 구현.
    # protected:  (we are all consenting adults here)

    def CompareArrays(self, m4Val) -> "int": ...


from NtlNaviMatrix4 import *  # noqa: F403 (it is fine)


# #endif
