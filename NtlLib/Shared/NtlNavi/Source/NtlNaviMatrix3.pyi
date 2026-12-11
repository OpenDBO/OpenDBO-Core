# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviMatrix3.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviMatrix3.h` (269 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////
#
# Matrix3 클래스
# 왼손 좌표계, 행벡터를 기준으로 구현된 3 X 3 행렬.
#
# \file		NtlNaviMatrix3.h
# \author		Jeong Ho, Rho
#////////////////////////////////////////////////////////////////////////


# #ifndef _NTL_NAVI_MATRIX3_H_  (preprocessor? i barely know her)
_NTL_NAVI_MATRIX3_H_ = True


from NtlNaviVector3 import *  # noqa: F403 (it is fine)


class CNtlNaviMatrix3:
    # protected:  (we are all consenting adults here)

    union
        m_fSAElem = [None] * 9  # was float[9]
        float m_fDAElem[3][3]


    # public:  (we are all consenting adults here)

    def __init__(self, bIdentity=False): ...

    def __init__(self, m3Val): ...

    def __init__(self, v3ValX, v3ValY, v3ValZ): ...

    def __init__(self, f00, f01, f02, f10, f11, f12, f20, f21, f22): ...

    def __init__(self, pfVal): ...

    def __del__(self):
        return


    # public:  (we are all consenting adults here)
    def GetElem(self, nIdx) -> "float": ...

    def GetElem(self, nRow, nCol) -> "float": ...


    def SetElem(self, nRow, nCol, fVal) -> None: ...

    def SetElem(self, f00, f01, f02, f10, f11, f12, f20, f21, f22) -> None: ...

    def SetElem(self, v3ValX, v3ValY, v3ValZ) -> None: ...

    def SetElem(self, pfVal) -> None: ...


    def GetRow(self, nRow) -> "CNtlNaviVector3": ...

    def GetRow(self, nRow) -> "CNtlNaviVector3": ...

    def GetRow(self, nRow, v3Val) -> None: ...

    def SetRow(self, nRow, v3Val) -> None: ...


    def GetCol(self, nRow) -> "CNtlNaviVector3": ...

    def GetCol(self, nCol, v3Val) -> None: ...


    def SetCol(self, nCol, v3Val) -> None: ...

    def Scale(self, fX, fY, fZ) -> None: ...

    # public:  (we are all consenting adults here)

    # 행렬의 모든 요소들을 무효화한다.

    def MakeInvalid(self) -> None: ...


    # 영 행렬로 만든다.

    def MakeZero(self) -> None: ...


    # 단위 행렬로 만든다.

    def MakeIdentity(self) -> None: ...


    # 대각 행렬로 만든다.

    def MakeDiagonal(self, fVal) -> None: ...

    def MakeDiagonal(self, f00, f11, f22) -> None: ...

    def MakeDiagonal(self, v3Val) -> None: ...


    # 오일러(Euler) 회전.
    # 정규직교(Orthonormal) 행렬을 대상으로 동작한다.

    def GetEulerRotXYZ(self, fX, fY, fZ) -> None: ...

    def GetEulerRotXZY(self, fX, fY, fZ) -> None: ...

    def GetEulerRotYXZ(self, fX, fY, fZ) -> None: ...

    def GetEulerRotYZX(self, fX, fY, fZ) -> None: ...

    def GetEulerRotZXY(self, fX, fY, fZ) -> None: ...

    def GetEulerRotZYX(self, fX, fY, fZ) -> None: ...


    def MakeEulerRotX(self, fVal) -> None: ...

    def MakeEulerRotY(self, fVal) -> None: ...

    def MakeEulerRotZ(self, fVal) -> None: ...

    def MakeEulerRotXYZ(self, fX, fY, fZ) -> None: ...

    def MakeEulerRotXZY(self, fX, fY, fZ) -> None: ...

    def MakeEulerRotYXZ(self, fX, fY, fZ) -> None: ...

    def MakeEulerRotYZX(self, fX, fY, fZ) -> None: ...

    def MakeEulerRotZXY(self, fX, fY, fZ) -> None: ...

    def MakeEulerRotZYX(self, fX, fY, fZ) -> None: ...


    # 임의의 단위 백터를 기준으로 주어진 각 만큼 회전.
    # v3Axis는 단위 벡터이다.

    def GetAxisAngleFromRotMat(self, v3Axis, fAngle) -> None: ...

    def MakeRotMatFromAxisAngle(self, v3Axis, fAngle) -> None: ...


    # 행렬값.

    def GetDet(self) -> "float": ...


    # 역행렬.

    def CanInverse(self) -> "bool": ...

    def GetInverse(self, m3Val) -> "float": ...

    def MakeInverse(self) -> "float": ...


    # 전치 행렬.

    def GetTranspose(self) -> "CNtlNaviMatrix3": ...

    def MakeTranspose(self) -> None: ...


    # 대각 성분.

    def GetTrace(self) -> "float": ...


    # 연산자.
    # public:  (we are all consenting adults here)

    # 할당 연산자.

    inline CNtlNaviMatrix3& operator = ( const CNtlNaviMatrix3& m3Val )


    # 멤버 접근 연산자.

    def __operator__5b_5d__(self, nIdx) -> "float": ...

    def __operator__5b_5d__(self, nIdx) -> "float": ...


    def __operator___(self, nRow, nCol) -> "float": ...

    def __operator___(self, nRow, nCol) -> "float": ...


    # 비교 연산자.

    inline bool operator == ( const CNtlNaviMatrix3& m3Val ) const

    inline bool operator != ( const CNtlNaviMatrix3& m3Val ) const


    # 산술 연산자.

    def __operator__2d__(self) -> "CNtlNaviMatrix3": ...


    def __operator__2a__(self, fVal) -> "CNtlNaviMatrix3": ...

    def __operator__2f__(self, fVal) -> "CNtlNaviMatrix3": ...


    def __operator__2b__(self, m3Val) -> "CNtlNaviMatrix3": ...

    def __operator__2d__(self, m3Val) -> "CNtlNaviMatrix3": ...

    def __operator__2a__(self, m3Val) -> "CNtlNaviMatrix3": ...


    # 산술 반영 연산자.

    inline CNtlNaviMatrix3& operator *= ( float fVal )

    inline CNtlNaviMatrix3& operator /= ( float fVal )


    inline CNtlNaviMatrix3& operator += ( const CNtlNaviMatrix3& m3Val )

    inline CNtlNaviMatrix3& operator -= ( const CNtlNaviMatrix3& m3Val )

    inline CNtlNaviMatrix3& operator *= ( const CNtlNaviMatrix3& m3Val )


    # 형변환 연산자.

    def __operator__66_6c_6f_61_74_2a__(self): ...

    inline operator const float* const


    # Friend 처리 연산자.

    def __operator__2a__(self, fVal1, m3Val2) -> "friend CNtlNaviMatrix3": ...

    def __operator__2f__(self, fVal1, m3Val2) -> "friend CNtlNaviMatrix3": ...


    def __operator__2a__(self, v3Val1, m3Val2) -> "friend CNtlNaviVector3": ...

    def __operator__2a__(self, m3Val1, v3Val2) -> "friend CNtlNaviVector3": ...


    # 내부 구현.
    # protected:  (we are all consenting adults here)

    def CompareArrays(self, m3Val) -> "int": ...


from NtlNaviMatrix3 import *  # noqa: F403 (it is fine)


# #endif
