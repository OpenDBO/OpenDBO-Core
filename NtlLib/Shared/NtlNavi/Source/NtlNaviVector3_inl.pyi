# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviVector3_inl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviVector3.inl` (454 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////
#
# Vector3 클래스
#
# \file		NtlNaviVector3.inl
# \author		Jeong Ho, Rho
#////////////////////////////////////////////////////////////////////////



def __init__(self, bZero):
    if bZero:
        MakeZero()


def __init__(self, v3Val):
    SetElem( v3Val )


def __init__(self, fX, fY, fZ):
    SetElem( fX, fY, fZ )


def __init__(self, pfVal):
    SetElem( pfVal )


def GetX(self) -> "float":
    return m_fElem[0]


def GetX(self) -> "float":
    return m_fElem[0]


def GetY(self) -> "float":
    return m_fElem[1]


def GetY(self) -> "float":
    return m_fElem[1]


def GetZ(self) -> "float":
    return m_fElem[2]


def GetZ(self) -> "float":
    return m_fElem[2]


def GetXYZ(self, fX, fY, fZ) -> None:
    fX = m_fElem[0]
    fY = m_fElem[1]
    fZ = m_fElem[2]


def GetElem(self, nIdx) -> "float":
    return m_fElem[nIdx]


def GetElem(self, nIdx) -> "float":
    return m_fElem[nIdx]


def SetElem(self, fVal) -> None:
    m_fElem[0] = m_fElem[1] = m_fElem[2] = fVal


def SetElem(self, nIdx, fVal) -> None:
    m_fElem[nIdx] = fVal


def SetElem(self, v3Val) -> None:
    m_fElem[0] = v3Val.m_fElem[0]
    m_fElem[1] = v3Val.m_fElem[1]
    m_fElem[2] = v3Val.m_fElem[2]


def SetElem(self, fX, fY, fZ) -> None:
    m_fElem[0] = fX
    m_fElem[1] = fY
    m_fElem[2] = fZ


def SetElem(self, pfVal) -> None:
    m_fElem[0] = pfVal[0]
    m_fElem[1] = pfVal[1]
    m_fElem[2] = pfVal[2]


def MakeInvalid(self) -> None:
    m_fElem[0] = NAVI_FLT_MAX
    m_fElem[1] = NAVI_FLT_MAX
    m_fElem[2] = NAVI_FLT_MAX


def MakeUnitX(self) -> None:
    m_fElem[0] = 1.
    m_fElem[1] = 0.
    m_fElem[2] = 0.


def MakeUnitY(self) -> None:
    m_fElem[0] = 0.
    m_fElem[1] = 1.
    m_fElem[2] = 0.


def MakeUnitZ(self) -> None:
    m_fElem[0] = 0.
    m_fElem[1] = 0.
    m_fElem[2] = 1.


def MakeZero(self) -> None:
    m_fElem[0] = 0.
    m_fElem[1] = 0.
    m_fElem[2] = 0.


def GetNormalize(self) -> "CNtlNaviVector3":
    fLength = GetLength()

    if fLength <= NAVI_ZERO_THRESHOLD:
        return CNtlNaviVector3( NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX )

    fLength = 1. / fLength

    return CNtlNaviVector3( m_fElem[0] * fLength, m_fElem[1] * fLength, m_fElem[2] * fLength )


def MakeNormalize(self) -> None:
    *self = GetNormalize()


def MakeLerp(self, v3Val1, v3Val2, t) -> None:
    m_fElem[0] = v3Val1.m_fElem[0] + t * ( v3Val2.m_fElem[0] - v3Val1.m_fElem[0] )
    m_fElem[1] = v3Val1.m_fElem[1] + t * ( v3Val2.m_fElem[1] - v3Val1.m_fElem[1] )
    m_fElem[2] = v3Val1.m_fElem[2] + t * ( v3Val2.m_fElem[2] - v3Val1.m_fElem[2] )


def GetLength(self) -> "float":
    return sqrtf( m_fElem[0] * m_fElem[0] + m_fElem[1] * m_fElem[1] + m_fElem[2] * m_fElem[2] )


def GetLengthSquared(self) -> "float":
    return m_fElem[0] * m_fElem[0] + m_fElem[1] * m_fElem[1] + m_fElem[2] * m_fElem[2]


def GetDot(self, v3Val) -> "float":
    return m_fElem[0] * v3Val.m_fElem[0] + m_fElem[1] * v3Val.m_fElem[1] + m_fElem[2] * v3Val.m_fElem[2]


def GetCross(self, v3Val) -> "CNtlNaviVector3":
    return CNtlNaviVector3( m_fElem[1] * v3Val.m_fElem[2] - m_fElem[2] * v3Val.m_fElem[1], m_fElem[2] * v3Val.m_fElem[0] - m_fElem[0] * v3Val.m_fElem[2], m_fElem[0] * v3Val.m_fElem[1] - m_fElem[1] * v3Val.m_fElem[0] )


def MakeCross(self, v3Val) -> None:
    *self = GetCross( v3Val )


def GetVolume(self) -> "float":
    return m_fElem[0] * m_fElem[1] * m_fElem[2]


def GetDistance(self, v3Val) -> "float":
    return sqrtf( (m_fElem[0] - v3Val.m_fElem[0]) * (m_fElem[0] - v3Val.m_fElem[0]) + (m_fElem[1] - v3Val.m_fElem[1]) * (m_fElem[1] - v3Val.m_fElem[1]) + (m_fElem[2] - v3Val.m_fElem[2]) * (m_fElem[2] - v3Val.m_fElem[2]) )


def GetDistanceSquared(self, v3Val) -> "float":
    return
    (m_fElem[0] - v3Val.m_fElem[0]) * (m_fElem[0] - v3Val.m_fElem[0]) +
    (m_fElem[1] - v3Val.m_fElem[1]) * (m_fElem[1] - v3Val.m_fElem[1]) +
    (m_fElem[2] - v3Val.m_fElem[2]) * (m_fElem[2] - v3Val.m_fElem[2])


CNtlNaviVector3& CNtlNaviVector3.operator = ( const CNtlNaviVector3& v3Val )
    m_fElem[0] = v3Val.m_fElem[0]
    m_fElem[1] = v3Val.m_fElem[1]
    m_fElem[2] = v3Val.m_fElem[2]

    return *self


float& CNtlNaviVector3.operator [] ( int nIdx )
    return m_fElem[nIdx]


const float& CNtlNaviVector3.operator [] ( int nIdx ) const
    return m_fElem[nIdx]


def __operator___(self, nIdx) -> "float":
    return m_fElem[nIdx]


def __operator___(self, nIdx) -> "float":
    return m_fElem[nIdx]


bool CNtlNaviVector3.operator == ( const CNtlNaviVector3& v3Val ) const
    return CompareArrays( v3Val ) == 0


bool CNtlNaviVector3.operator != ( const CNtlNaviVector3& v3Val ) const
    return CompareArrays( v3Val ) != 0


CNtlNaviVector3 CNtlNaviVector3.operator - const
    return CNtlNaviVector3( -m_fElem[0], -m_fElem[1], -m_fElem[2] )


CNtlNaviVector3 CNtlNaviVector3.operator * ( float fVal ) const
    return CNtlNaviVector3( m_fElem[0] * fVal, m_fElem[1] * fVal, m_fElem[2] * fVal )


CNtlNaviVector3 CNtlNaviVector3.operator * ( const CNtlNaviVector3& v3Val ) const
    return CNtlNaviVector3( m_fElem[0] * v3Val.m_fElem[0], m_fElem[1] * v3Val.m_fElem[1], m_fElem[2] * v3Val.m_fElem[2] )


CNtlNaviVector3 CNtlNaviVector3.operator / ( float fVal ) const
    if fabsf( fVal ) <= NAVI_ZERO_THRESHOLD:
        return CNtlNaviVector3( NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX )

    fVal = 1. / fVal

    return CNtlNaviVector3( m_fElem[0] * fVal, m_fElem[1] * fVal, m_fElem[2] * fVal )


CNtlNaviVector3 CNtlNaviVector3.operator / ( const CNtlNaviVector3& v3Val ) const
    return CNtlNaviVector3( m_fElem[0] / v3Val.m_fElem[0], m_fElem[1] / v3Val.m_fElem[1], m_fElem[2] / v3Val.m_fElem[2] )


CNtlNaviVector3 CNtlNaviVector3.operator + ( const CNtlNaviVector3& v3Val ) const
    return CNtlNaviVector3( m_fElem[0] + v3Val.m_fElem[0], m_fElem[1] + v3Val.m_fElem[1], m_fElem[2] + v3Val.m_fElem[2] )


CNtlNaviVector3 CNtlNaviVector3.operator - ( const CNtlNaviVector3& v3Val ) const
    return CNtlNaviVector3( m_fElem[0] - v3Val.m_fElem[0], m_fElem[1] - v3Val.m_fElem[1], m_fElem[2] - v3Val.m_fElem[2] )


CNtlNaviVector3& CNtlNaviVector3.operator *= ( float fVal )
    m_fElem[0] *= fVal
    m_fElem[1] *= fVal
    m_fElem[2] *= fVal

    return *self


CNtlNaviVector3& CNtlNaviVector3.operator *= ( const CNtlNaviVector3& v3Val )
    m_fElem[0] *= v3Val.m_fElem[0]
    m_fElem[1] *= v3Val.m_fElem[1]
    m_fElem[2] *= v3Val.m_fElem[2]

    return *self


CNtlNaviVector3& CNtlNaviVector3.operator /= ( float fVal )
    if fabsf( fVal ) <= NAVI_ZERO_THRESHOLD:
        m_fElem[0] = NAVI_FLT_MAX
        m_fElem[1] = NAVI_FLT_MAX
        m_fElem[2] = NAVI_FLT_MAX
    else:
        fVal = 1. / fVal

        m_fElem[0] *= fVal
        m_fElem[1] *= fVal
        m_fElem[2] *= fVal

    return *self


CNtlNaviVector3& CNtlNaviVector3.operator /= ( const CNtlNaviVector3& v3Val )
    m_fElem[0] /= v3Val.m_fElem[0]
    m_fElem[1] /= v3Val.m_fElem[1]
    m_fElem[2] /= v3Val.m_fElem[2]

    return *self


CNtlNaviVector3& CNtlNaviVector3.operator += ( const CNtlNaviVector3& v3Val )
    m_fElem[0] += v3Val.m_fElem[0]
    m_fElem[1] += v3Val.m_fElem[1]
    m_fElem[2] += v3Val.m_fElem[2]

    return *self


CNtlNaviVector3& CNtlNaviVector3.operator -= ( const CNtlNaviVector3& v3Val )
    m_fElem[0] -= v3Val.m_fElem[0]
    m_fElem[1] -= v3Val.m_fElem[1]
    m_fElem[2] -= v3Val.m_fElem[2]

    return *self


CNtlNaviVector3.operator float* ( void )
    return m_fElem


CNtlNaviVector3.operator const float* const
    return m_fElem


float CNtlNaviVector3.operator | ( const CNtlNaviVector3& v3Val ) const
    return m_fElem[0] * v3Val.m_fElem[0] + m_fElem[1] * v3Val.m_fElem[1] + m_fElem[2] * v3Val.m_fElem[2]


CNtlNaviVector3 CNtlNaviVector3.operator ^ ( const CNtlNaviVector3& v3Val ) const
    return CNtlNaviVector3( m_fElem[1] * v3Val.m_fElem[2] - m_fElem[2] * v3Val.m_fElem[1], m_fElem[2] * v3Val.m_fElem[0] - m_fElem[0] * v3Val.m_fElem[2], m_fElem[0] * v3Val.m_fElem[1] - m_fElem[1] * v3Val.m_fElem[0] )


CNtlNaviVector3& CNtlNaviVector3.operator |= ( const CNtlNaviVector3& v3Val )
    *self = *self * (*self | v3Val)

    return *self


CNtlNaviVector3& CNtlNaviVector3.operator ^= ( const CNtlNaviVector3& v3Val )
    *self = *self ^ v3Val

    return *self


def __operator__2a__(fVal1, v3Val2) -> "CNtlNaviVector3":
    return CNtlNaviVector3( fVal1 * v3Val2.m_fElem[0], fVal1 * v3Val2.m_fElem[1], fVal1 * v3Val2.m_fElem[2] )


def __operator__2f__(fVal1, v3Val2) -> "CNtlNaviVector3":
    if fabsf( fVal1 ) <= NAVI_ZERO_THRESHOLD:
        return CNtlNaviVector3( NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX )

    fVal1 = 1. / fVal1

    return CNtlNaviVector3( fVal1 * v3Val2.m_fElem[0], fVal1 * v3Val2.m_fElem[1], fVal1 * v3Val2.m_fElem[2] )


def CompareArrays(self, v3Val) -> "int":
    return memcmp( m_fElem, v3Val.m_fElem, len(float)*3 )
