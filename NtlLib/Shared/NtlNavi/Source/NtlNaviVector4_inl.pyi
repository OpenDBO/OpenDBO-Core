# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviVector4_inl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviVector4.inl` (367 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////
#
# Vector4 클래스.
#
# \file		CNtlNaviVector4.inl
# \author		Jeong Ho, Rho
#////////////////////////////////////////////////////////////////////////


def __init__(self, bZero):
    if bZero:
        MakeZero()


def __init__(self, v4Val):
    SetElem( v4Val )


def __init__(self, fX, fY, fZ, fW):
    SetElem( fX, fY, fZ, fW )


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


def GetW(self) -> "float":
    return m_fElem[3]


def GetW(self) -> "float":
    return m_fElem[3]


def GetXYZW(self, fX, fY, fZ, fW) -> None:
    fX = m_fElem[0]
    fY = m_fElem[1]
    fZ = m_fElem[2]
    fW = m_fElem[3]


def GetElem(self, nIdx) -> "float":
    return m_fElem[nIdx]


def GetElem(self, nIdx) -> "float":
    return m_fElem[nIdx]


def SetElem(self, fVal) -> None:
    m_fElem[0] = m_fElem[1] = m_fElem[2] = m_fElem[3] = fVal


def SetElem(self, v4Val) -> None:
    m_fElem[0] = v4Val.m_fElem[0]
    m_fElem[1] = v4Val.m_fElem[1]
    m_fElem[2] = v4Val.m_fElem[2]
    m_fElem[3] = v4Val.m_fElem[3]


def SetElem(self, fX, fY, fZ, fW) -> None:
    m_fElem[0] = fX
    m_fElem[1] = fY
    m_fElem[2] = fZ
    m_fElem[3] = fW


def SetElem(self, pfVal) -> None:
    m_fElem[0] = pfVal[0]
    m_fElem[1] = pfVal[1]
    m_fElem[2] = pfVal[2]
    m_fElem[3] = pfVal[3]


def MakeInvalid(self) -> None:
    m_fElem[0] = NAVI_FLT_MAX
    m_fElem[1] = NAVI_FLT_MAX
    m_fElem[2] = NAVI_FLT_MAX
    m_fElem[3] = NAVI_FLT_MAX


def MakeUnitX(self) -> None:
    m_fElem[0] = 1.
    m_fElem[1] = 0.
    m_fElem[2] = 0.
    m_fElem[3] = 0.


def MakeUnitY(self) -> None:
    m_fElem[0] = 0.
    m_fElem[1] = 1.
    m_fElem[2] = 0.
    m_fElem[3] = 0.


def MakeUnitZ(self) -> None:
    m_fElem[0] = 0.
    m_fElem[1] = 0.
    m_fElem[2] = 1.
    m_fElem[3] = 0.


def MakeUnitW(self) -> None:
    m_fElem[0] = 0.
    m_fElem[1] = 0.
    m_fElem[2] = 0.
    m_fElem[3] = 1.


def MakeZero(self) -> None:
    m_fElem[0] = 0.
    m_fElem[1] = 0.
    m_fElem[2] = 0.
    m_fElem[3] = 0.


def GetNormalize(self) -> "CNtlNaviVector4":
    v4Temp: "CNtlNaviVector4" = None

    fLength = GetLength()

    if fLength <= NAVI_ZERO_THRESHOLD:
        v4Temp.MakeInvalid()
        return v4Temp
    else:
        fLength = 1. / fLength

        v4Temp.m_fElem[0] *= fLength
        v4Temp.m_fElem[1] *= fLength
        v4Temp.m_fElem[2] *= fLength
        v4Temp.m_fElem[3] *= fLength

        return v4Temp


def MakeNormalize(self) -> None:
    *self = GetNormalize()


def GetLength(self) -> "float":
    return sqrtf( m_fElem[0] * m_fElem[0] + m_fElem[1] * m_fElem[1] + m_fElem[2] * m_fElem[2] + m_fElem[3] * m_fElem[3] )


def GetLengthSquared(self) -> "float":
    return m_fElem[0] * m_fElem[0] + m_fElem[1] * m_fElem[1] + m_fElem[2] * m_fElem[2] + m_fElem[3] * m_fElem[3]


CNtlNaviVector4& CNtlNaviVector4.operator = ( const CNtlNaviVector4& v4Val )
    m_fElem[0] = v4Val.m_fElem[0]
    m_fElem[1] = v4Val.m_fElem[1]
    m_fElem[2] = v4Val.m_fElem[2]
    m_fElem[3] = v4Val.m_fElem[3]

    return *self


float& CNtlNaviVector4.operator [] ( int nIdx )
    return m_fElem[nIdx]


const float& CNtlNaviVector4.operator [] ( int nIdx ) const
    return m_fElem[nIdx]


def __operator___(self, nIdx) -> "float":
    return m_fElem[nIdx]


def __operator___(self, nIdx) -> "float":
    return m_fElem[nIdx]


bool CNtlNaviVector4.operator == ( const CNtlNaviVector4& v4Val ) const
    return CompareArrays( v4Val ) == 0


bool CNtlNaviVector4.operator != ( const CNtlNaviVector4& v4Val ) const
    return CompareArrays( v4Val ) != 0


CNtlNaviVector4 CNtlNaviVector4.operator - const
    return CNtlNaviVector4( -m_fElem[0], -m_fElem[1], -m_fElem[2], -m_fElem[3] )


CNtlNaviVector4 CNtlNaviVector4.operator * ( float fVal ) const
    return CNtlNaviVector4( m_fElem[0] * fVal, m_fElem[1] * fVal, m_fElem[2] * fVal, m_fElem[3] * fVal )


CNtlNaviVector4 CNtlNaviVector4.operator * ( const CNtlNaviVector4& v4Val ) const
    return CNtlNaviVector4( m_fElem[0] * v4Val.m_fElem[0], m_fElem[1] * v4Val.m_fElem[1], m_fElem[2] * v4Val.m_fElem[2], m_fElem[3] * v4Val.m_fElem[3] )


CNtlNaviVector4 CNtlNaviVector4.operator / ( float fVal ) const
    if fabsf( fVal ) <= NAVI_ZERO_THRESHOLD:
        return CNtlNaviVector4( NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX )

    fVal = 1. / fVal

    return CNtlNaviVector4( m_fElem[0] * fVal, m_fElem[1] * fVal, m_fElem[2] * fVal, m_fElem[3] * fVal )


CNtlNaviVector4 CNtlNaviVector4.operator / ( const CNtlNaviVector4& v4Val ) const
    return CNtlNaviVector4( m_fElem[0] / v4Val.m_fElem[0], m_fElem[1] / v4Val.m_fElem[1], m_fElem[2] / v4Val.m_fElem[2], m_fElem[3] / v4Val.m_fElem[3] )


CNtlNaviVector4 CNtlNaviVector4.operator + ( const CNtlNaviVector4& v4Val ) const
    return CNtlNaviVector4( m_fElem[0] + v4Val.m_fElem[0], m_fElem[1] + v4Val.m_fElem[1], m_fElem[2] + v4Val.m_fElem[2], m_fElem[3] + v4Val.m_fElem[3] )


CNtlNaviVector4 CNtlNaviVector4.operator - ( const CNtlNaviVector4& v4Val ) const
    return CNtlNaviVector4( m_fElem[0] - v4Val.m_fElem[0], m_fElem[1] - v4Val.m_fElem[1], m_fElem[2] - v4Val.m_fElem[2], m_fElem[3] - v4Val.m_fElem[3] )


CNtlNaviVector4& CNtlNaviVector4.operator *= ( float fVal )
    m_fElem[0] *= fVal
    m_fElem[1] *= fVal
    m_fElem[2] *= fVal
    m_fElem[3] *= fVal

    return *self


CNtlNaviVector4& CNtlNaviVector4.operator *= ( const CNtlNaviVector4& v4Val )
    m_fElem[0] *= v4Val.m_fElem[0]
    m_fElem[1] *= v4Val.m_fElem[1]
    m_fElem[2] *= v4Val.m_fElem[2]
    m_fElem[3] *= v4Val.m_fElem[3]

    return *self


CNtlNaviVector4& CNtlNaviVector4.operator /= ( float fVal )
    if fabsf( fVal ) <= NAVI_ZERO_THRESHOLD:
        MakeInvalid()
    else:
        fVal = 1. / fVal

        m_fElem[0] *= fVal
        m_fElem[1] *= fVal
        m_fElem[2] *= fVal
        m_fElem[3] *= fVal

    return *self


CNtlNaviVector4& CNtlNaviVector4.operator /= ( const CNtlNaviVector4& v4Val )
    m_fElem[0] /= v4Val.m_fElem[0]
    m_fElem[1] /= v4Val.m_fElem[1]
    m_fElem[2] /= v4Val.m_fElem[2]
    m_fElem[3] /= v4Val.m_fElem[3]

    return *self


CNtlNaviVector4& CNtlNaviVector4.operator += ( const CNtlNaviVector4& v4Val )
    m_fElem[0] += v4Val.m_fElem[0]
    m_fElem[1] += v4Val.m_fElem[1]
    m_fElem[2] += v4Val.m_fElem[2]
    m_fElem[3] += v4Val.m_fElem[3]

    return *self


CNtlNaviVector4& CNtlNaviVector4.operator -= ( const CNtlNaviVector4& v4Val )
    m_fElem[0] -= v4Val.m_fElem[0]
    m_fElem[1] -= v4Val.m_fElem[1]
    m_fElem[2] -= v4Val.m_fElem[2]
    m_fElem[3] -= v4Val.m_fElem[3]

    return *self


CNtlNaviVector4.operator float* ( void )
    return m_fElem


CNtlNaviVector4.operator const float* const
    return m_fElem


def CompareArrays(self, v4Val) -> "int":
    return memcmp( m_fElem, v4Val.m_fElem, len(float)*4 )
