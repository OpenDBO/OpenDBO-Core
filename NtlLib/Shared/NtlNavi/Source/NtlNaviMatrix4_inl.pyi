# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviMatrix4_inl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviMatrix4.inl` (715 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////
#
# Matrix4 클래스
# 왼손 좌표계, 행벡터를 기준으로 구현된 4 X 4 매트릭.
#
# \file		CNtlNaviMatrix4.h
# \author		Jeong Ho, Rho
#////////////////////////////////////////////////////////////////////////


def __init__(self, bIdentity):
    if bIdentity:
        MakeIdentity()


def __init__(self, m3Val):
    SetElem( m3Val )

    m_fDAElem[0][3] = 0.
    m_fDAElem[1][3] = 0.
    m_fDAElem[2][3] = 0.

    m_fDAElem[3][0] = 0.
    m_fDAElem[3][1] = 0.
    m_fDAElem[3][2] = 0.
    m_fDAElem[3][3] = 1.


def __init__(self, m3Rot, v3Trans):
    SetElem( m3Rot, v3Trans )

    m_fDAElem[0][3] = 0.
    m_fDAElem[1][3] = 0.
    m_fDAElem[2][3] = 0.

    m_fDAElem[3][3] = 1.


def __init__(self, m4Val):
    SetElem( m4Val )


def __init__(self, v3ValX, v3ValY, v3ValZ):
    SetElem( v3ValX, v3ValY, v3ValZ )

    m_fDAElem[0][3] = 0.
    m_fDAElem[1][3] = 0.
    m_fDAElem[2][3] = 0.

    m_fDAElem[3][0] = 0.
    m_fDAElem[3][1] = 0.
    m_fDAElem[3][2] = 0.
    m_fDAElem[3][3] = 1.


def __init__(self, v3ValX, v3ValY, v3ValZ, v3ValT):
    SetElem( v3ValX, v3ValY, v3ValZ, v3ValT )

    m_fDAElem[0][3] = 0.
    m_fDAElem[1][3] = 0.
    m_fDAElem[2][3] = 0.
    m_fDAElem[3][3] = 1.


def __init__(self, v4ValX, v4ValY, v4ValZ):
    SetElem( v4ValX, v4ValY, v4ValZ )

    m_fDAElem[3][0] = 0.
    m_fDAElem[3][1] = 0.
    m_fDAElem[3][2] = 0.
    m_fDAElem[3][3] = 1.


def __init__(self, v4ValX, v4ValY, v4ValZ, v4ValT):
    SetElem( v4ValX, v4ValY, v4ValZ, v4ValT )


def __init__(self, f00, f01, f02, f03, f10, f11, f12, f13, f20, f21, f22, f23, f30, f31, f32, f33):
    m_fDAElem[0][0] = f00
    m_fDAElem[0][1] = f01
    m_fDAElem[0][2] = f02
    m_fDAElem[0][3] = f03
    m_fDAElem[1][0] = f10
    m_fDAElem[1][1] = f11
    m_fDAElem[1][2] = f12
    m_fDAElem[1][3] = f13
    m_fDAElem[2][0] = f20
    m_fDAElem[2][1] = f21
    m_fDAElem[2][2] = f22
    m_fDAElem[2][3] = f23
    m_fDAElem[3][0] = f30
    m_fDAElem[3][1] = f31
    m_fDAElem[3][2] = f32
    m_fDAElem[3][3] = f33


def __init__(self, pfVal):
    SetElem( pfVal )


def GetElem(self, nIdx) -> "float":
    return m_fSAElem[nIdx]


def GetElem(self, nRow, nCol) -> "float":
    return m_fDAElem[nRow][nCol]


def SetElem(self, nRow, nCol, fVal) -> None:
    m_fDAElem[nRow][nCol] = fVal


def SetElem(self, m3Val) -> None:
    pVal = m3Val

    m_fDAElem[0][0] = pVal[0]
    m_fDAElem[0][1] = pVal[1]
    m_fDAElem[0][2] = pVal[2]
    m_fDAElem[1][0] = pVal[3]
    m_fDAElem[1][1] = pVal[4]
    m_fDAElem[1][2] = pVal[5]
    m_fDAElem[2][0] = pVal[6]
    m_fDAElem[2][1] = pVal[7]
    m_fDAElem[2][2] = pVal[8]


def SetElem(self, m3Rot, v3Trans) -> None:
    pVal = m3Rot

    m_fDAElem[0][0] = pVal[0]
    m_fDAElem[0][1] = pVal[1]
    m_fDAElem[0][2] = pVal[2]
    m_fDAElem[1][0] = pVal[3]
    m_fDAElem[1][1] = pVal[4]
    m_fDAElem[1][2] = pVal[5]
    m_fDAElem[2][0] = pVal[6]
    m_fDAElem[2][1] = pVal[7]
    m_fDAElem[2][2] = pVal[8]

    pVal = v3Trans

    m_fDAElem[3][0] = pVal[0]
    m_fDAElem[3][1] = pVal[1]
    m_fDAElem[3][2] = pVal[2]


def SetElem(self, v3ValX, v3ValY, v3ValZ) -> None:
    v3ValX.GetXYZ( m_fDAElem[0][0], m_fDAElem[0][1], m_fDAElem[0][2] )
    v3ValY.GetXYZ( m_fDAElem[1][0], m_fDAElem[1][1], m_fDAElem[1][2] )
    v3ValZ.GetXYZ( m_fDAElem[2][0], m_fDAElem[2][1], m_fDAElem[2][2] )


def SetElem(self, v3ValX, v3ValY, v3ValZ, v3ValT) -> None:
    v3ValX.GetXYZ( m_fDAElem[0][0], m_fDAElem[0][1], m_fDAElem[0][2] )
    v3ValY.GetXYZ( m_fDAElem[1][0], m_fDAElem[1][1], m_fDAElem[1][2] )
    v3ValZ.GetXYZ( m_fDAElem[2][0], m_fDAElem[2][1], m_fDAElem[2][2] )
    v3ValT.GetXYZ( m_fDAElem[3][0], m_fDAElem[3][1], m_fDAElem[3][2] )


def SetElem(self, v4ValX, v4ValY, v4ValZ) -> None:
    v4ValX.GetXYZW( m_fDAElem[0][0], m_fDAElem[0][1], m_fDAElem[0][2], m_fDAElem[0][3] )
    v4ValY.GetXYZW( m_fDAElem[1][0], m_fDAElem[1][1], m_fDAElem[1][2], m_fDAElem[1][3] )
    v4ValZ.GetXYZW( m_fDAElem[2][0], m_fDAElem[2][1], m_fDAElem[2][2], m_fDAElem[2][3] )


def SetElem(self, v4ValX, v4ValY, v4ValZ, v4ValT) -> None:
    v4ValX.GetXYZW( m_fDAElem[0][0], m_fDAElem[0][1], m_fDAElem[0][2], m_fDAElem[0][3] )
    v4ValY.GetXYZW( m_fDAElem[1][0], m_fDAElem[1][1], m_fDAElem[1][2], m_fDAElem[1][3] )
    v4ValZ.GetXYZW( m_fDAElem[2][0], m_fDAElem[2][1], m_fDAElem[2][2], m_fDAElem[2][3] )
    v4ValT.GetXYZW( m_fDAElem[3][0], m_fDAElem[3][1], m_fDAElem[3][2], m_fDAElem[3][3] )


def SetElem(self, f00, f01, f02, f03, f10, f11, f12, f13, f20, f21, f22, f23, f30, f31, f32, f33) -> None:
    m_fDAElem[0][0] = f00
    m_fDAElem[0][1] = f01
    m_fDAElem[0][2] = f02
    m_fDAElem[0][3] = f03
    m_fDAElem[1][0] = f10
    m_fDAElem[1][1] = f11
    m_fDAElem[1][2] = f12
    m_fDAElem[1][3] = f13
    m_fDAElem[2][0] = f20
    m_fDAElem[2][1] = f21
    m_fDAElem[2][2] = f22
    m_fDAElem[2][3] = f23
    m_fDAElem[3][0] = f30
    m_fDAElem[3][1] = f31
    m_fDAElem[3][2] = f32
    m_fDAElem[3][3] = f33


def SetElem(self, pfVal) -> None:
    memcpy( m_fSAElem, pfVal, len(float)*16 )


def GetRow(self, nRow) -> "CNtlNaviVector3":
    return *(CNtlNaviVector3*)&m_fDAElem[nRow][0]


def GetRow(self, nRow) -> "CNtlNaviVector3":
    return *(const CNtlNaviVector3*)&m_fDAElem[nRow][0]


def GetRow(self, nRow, v3Val) -> None:
    v3Val.SetElem( m_fDAElem[nRow][0], m_fDAElem[nRow][1], m_fDAElem[nRow][2] )


def SetRow(self, nRow, v3Val) -> None:
    v3Val.GetXYZ( m_fDAElem[nRow][0], m_fDAElem[nRow][1], m_fDAElem[nRow][2] )


def GetCol(self, nCol) -> "CNtlNaviVector3":
    return CNtlNaviVector3( m_fDAElem[0][nCol], m_fDAElem[1][nCol], m_fDAElem[2][nCol] )


def GetCol(self, nCol, v3Val) -> None:
    v3Val.SetElem( m_fDAElem[0][nCol], m_fDAElem[1][nCol], m_fDAElem[2][nCol] )


def SetCol(self, nCol, v3Val) -> None:
    v3Val.GetXYZ( m_fDAElem[0][nCol], m_fDAElem[1][nCol], m_fDAElem[2][nCol] )


def MakeInvalid(self) -> None:
    m_fDAElem[0][0] = NAVI_FLT_MAX
    m_fDAElem[0][1] = NAVI_FLT_MAX
    m_fDAElem[0][2] = NAVI_FLT_MAX
    m_fDAElem[0][3] = NAVI_FLT_MAX
    m_fDAElem[1][0] = NAVI_FLT_MAX
    m_fDAElem[1][1] = NAVI_FLT_MAX
    m_fDAElem[1][2] = NAVI_FLT_MAX
    m_fDAElem[1][3] = NAVI_FLT_MAX
    m_fDAElem[2][0] = NAVI_FLT_MAX
    m_fDAElem[2][1] = NAVI_FLT_MAX
    m_fDAElem[2][2] = NAVI_FLT_MAX
    m_fDAElem[2][3] = NAVI_FLT_MAX
    m_fDAElem[3][0] = NAVI_FLT_MAX
    m_fDAElem[3][1] = NAVI_FLT_MAX
    m_fDAElem[3][2] = NAVI_FLT_MAX
    m_fDAElem[3][3] = NAVI_FLT_MAX


def MakeZero(self) -> None:
    m_fDAElem[0][0] = 0.
    m_fDAElem[0][1] = 0.
    m_fDAElem[0][2] = 0.
    m_fDAElem[0][3] = 0.
    m_fDAElem[1][0] = 0.
    m_fDAElem[1][1] = 0.
    m_fDAElem[1][2] = 0.
    m_fDAElem[1][3] = 0.
    m_fDAElem[2][0] = 0.
    m_fDAElem[2][1] = 0.
    m_fDAElem[2][2] = 0.
    m_fDAElem[2][3] = 0.
    m_fDAElem[3][0] = 0.
    m_fDAElem[3][1] = 0.
    m_fDAElem[3][2] = 0.
    m_fDAElem[3][3] = 0.


def MakeIdentity(self) -> None:
    m_fDAElem[0][0] = 1.
    m_fDAElem[0][1] = 0.
    m_fDAElem[0][2] = 0.
    m_fDAElem[0][3] = 0.
    m_fDAElem[1][0] = 0.
    m_fDAElem[1][1] = 1.
    m_fDAElem[1][2] = 0.
    m_fDAElem[1][3] = 0.
    m_fDAElem[2][0] = 0.
    m_fDAElem[2][1] = 0.
    m_fDAElem[2][2] = 1.
    m_fDAElem[2][3] = 0.
    m_fDAElem[3][0] = 0.
    m_fDAElem[3][1] = 0.
    m_fDAElem[3][2] = 0.
    m_fDAElem[3][3] = 1.


def GetDet(self) -> "float":
    fA0 = m_fSAElem[ 0]*m_fSAElem[ 5] - m_fSAElem[ 1]*m_fSAElem[ 4]
    fA1 = m_fSAElem[ 0]*m_fSAElem[ 6] - m_fSAElem[ 2]*m_fSAElem[ 4]
    fA2 = m_fSAElem[ 0]*m_fSAElem[ 7] - m_fSAElem[ 3]*m_fSAElem[ 4]
    fA3 = m_fSAElem[ 1]*m_fSAElem[ 6] - m_fSAElem[ 2]*m_fSAElem[ 5]
    fA4 = m_fSAElem[ 1]*m_fSAElem[ 7] - m_fSAElem[ 3]*m_fSAElem[ 5]
    fA5 = m_fSAElem[ 2]*m_fSAElem[ 7] - m_fSAElem[ 3]*m_fSAElem[ 6]
    fB0 = m_fSAElem[ 8]*m_fSAElem[13] - m_fSAElem[ 9]*m_fSAElem[12]
    fB1 = m_fSAElem[ 8]*m_fSAElem[14] - m_fSAElem[10]*m_fSAElem[12]
    fB2 = m_fSAElem[ 8]*m_fSAElem[15] - m_fSAElem[11]*m_fSAElem[12]
    fB3 = m_fSAElem[ 9]*m_fSAElem[14] - m_fSAElem[10]*m_fSAElem[13]
    fB4 = m_fSAElem[ 9]*m_fSAElem[15] - m_fSAElem[11]*m_fSAElem[13]
    fB5 = m_fSAElem[10]*m_fSAElem[15] - m_fSAElem[11]*m_fSAElem[14]

    return fA0 * fB5 - fA1 * fB4 + fA2 * fB3 + fA3 * fB2 - fA4 * fB1 + fA5 * fB0


def CanInverse(self) -> "bool":
    return fabsf( GetDet() ) > NAVI_ZERO_THRESHOLD


def GetInverse(self, m4Val) -> "float":
    fA0 = m_fSAElem[ 0]*m_fSAElem[ 5] - m_fSAElem[ 1]*m_fSAElem[ 4]
    fA1 = m_fSAElem[ 0]*m_fSAElem[ 6] - m_fSAElem[ 2]*m_fSAElem[ 4]
    fA2 = m_fSAElem[ 0]*m_fSAElem[ 7] - m_fSAElem[ 3]*m_fSAElem[ 4]
    fA3 = m_fSAElem[ 1]*m_fSAElem[ 6] - m_fSAElem[ 2]*m_fSAElem[ 5]
    fA4 = m_fSAElem[ 1]*m_fSAElem[ 7] - m_fSAElem[ 3]*m_fSAElem[ 5]
    fA5 = m_fSAElem[ 2]*m_fSAElem[ 7] - m_fSAElem[ 3]*m_fSAElem[ 6]
    fB0 = m_fSAElem[ 8]*m_fSAElem[13] - m_fSAElem[ 9]*m_fSAElem[12]
    fB1 = m_fSAElem[ 8]*m_fSAElem[14] - m_fSAElem[10]*m_fSAElem[12]
    fB2 = m_fSAElem[ 8]*m_fSAElem[15] - m_fSAElem[11]*m_fSAElem[12]
    fB3 = m_fSAElem[ 9]*m_fSAElem[14] - m_fSAElem[10]*m_fSAElem[13]
    fB4 = m_fSAElem[ 9]*m_fSAElem[15] - m_fSAElem[11]*m_fSAElem[13]
    fB5 = m_fSAElem[10]*m_fSAElem[15] - m_fSAElem[11]*m_fSAElem[14]

    fDet = fA0 * fB5 - fA1 * fB4 + fA2 * fB3 + fA3 * fB2 - fA4 * fB1 + fA5 * fB0

    if fabsf( fDet ) <= NAVI_ZERO_THRESHOLD:
        m4Val.MakeInvalid()
        return fDet

    fIDet = 1. / fDet

    m4Val.m_fDAElem[0][0] = (+ m_fSAElem[ 5]*fB5 - m_fSAElem[ 6]*fB4 + m_fSAElem[ 7]*fB3) * fIDet
    m4Val.m_fDAElem[1][0] = (- m_fSAElem[ 4]*fB5 + m_fSAElem[ 6]*fB2 - m_fSAElem[ 7]*fB1) * fIDet
    m4Val.m_fDAElem[2][0] = (+ m_fSAElem[ 4]*fB4 - m_fSAElem[ 5]*fB2 + m_fSAElem[ 7]*fB0) * fIDet
    m4Val.m_fDAElem[3][0] = (- m_fSAElem[ 4]*fB3 + m_fSAElem[ 5]*fB1 - m_fSAElem[ 6]*fB0) * fIDet
    m4Val.m_fDAElem[0][1] = (- m_fSAElem[ 1]*fB5 + m_fSAElem[ 2]*fB4 - m_fSAElem[ 3]*fB3) * fIDet
    m4Val.m_fDAElem[1][1] = (+ m_fSAElem[ 0]*fB5 - m_fSAElem[ 2]*fB2 + m_fSAElem[ 3]*fB1) * fIDet
    m4Val.m_fDAElem[2][1] = (- m_fSAElem[ 0]*fB4 + m_fSAElem[ 1]*fB2 - m_fSAElem[ 3]*fB0) * fIDet
    m4Val.m_fDAElem[3][1] = (+ m_fSAElem[ 0]*fB3 - m_fSAElem[ 1]*fB1 + m_fSAElem[ 2]*fB0) * fIDet
    m4Val.m_fDAElem[0][2] = (+ m_fSAElem[13]*fA5 - m_fSAElem[14]*fA4 + m_fSAElem[15]*fA3) * fIDet
    m4Val.m_fDAElem[1][2] = (- m_fSAElem[12]*fA5 + m_fSAElem[14]*fA2 - m_fSAElem[15]*fA1) * fIDet
    m4Val.m_fDAElem[2][2] = (+ m_fSAElem[12]*fA4 - m_fSAElem[13]*fA2 + m_fSAElem[15]*fA0) * fIDet
    m4Val.m_fDAElem[3][2] = (- m_fSAElem[12]*fA3 + m_fSAElem[13]*fA1 - m_fSAElem[14]*fA0) * fIDet
    m4Val.m_fDAElem[0][3] = (- m_fSAElem[ 9]*fA5 + m_fSAElem[10]*fA4 - m_fSAElem[11]*fA3) * fIDet
    m4Val.m_fDAElem[1][3] = (+ m_fSAElem[ 8]*fA5 - m_fSAElem[10]*fA2 + m_fSAElem[11]*fA1) * fIDet
    m4Val.m_fDAElem[2][3] = (- m_fSAElem[ 8]*fA4 + m_fSAElem[ 9]*fA2 - m_fSAElem[11]*fA0) * fIDet
    m4Val.m_fDAElem[3][3] = (+ m_fSAElem[ 8]*fA3 - m_fSAElem[ 9]*fA1 + m_fSAElem[10]*fA0) * fIDet

    return fDet


def MakeInverse(self) -> "float":
    return GetInverse( *self )


def GetTranspose(self) -> "CNtlNaviMatrix4":
    matTranspose: "CNtlNaviMatrix4" = None

    for i in range(0, 4):
        for j in range(0, 4):
            matTranspose.m_fDAElem[j][i] = m_fDAElem[i][j]

    return matTranspose


def MakeTranspose(self) -> None:
    fTemp: "float" = None

    int i, j
    for i in range(0, 3):
        for j in range(i + 1, 4):
            fTemp = m_fDAElem[i][j]
            m_fDAElem[i][j] = m_fDAElem[j][i]
            m_fDAElem[j][i] = fTemp


def GetTrace(self) -> "float":
    return m_fDAElem[0][0] + m_fDAElem[1][1] + m_fDAElem[2][2] + m_fDAElem[3][3]


CNtlNaviMatrix4& CNtlNaviMatrix4.operator = ( const CNtlNaviMatrix3& m3Val )
    SetElem( m3Val )

    return *self


CNtlNaviMatrix4& CNtlNaviMatrix4.operator = ( const CNtlNaviMatrix4& m4Val )
    SetElem( m4Val )

    return *self


float* CNtlNaviMatrix4.operator [] ( int nIdx )
    return m_fDAElem[nIdx]


const float* CNtlNaviMatrix4.operator [] ( int nIdx ) const
    return m_fDAElem[nIdx]


def __operator___(self, nRow, nCol) -> "float":
    return m_fDAElem[nRow][nCol]


def __operator___(self, nRow, nCol) -> "float":
    return m_fDAElem[nRow][nCol]


bool CNtlNaviMatrix4.operator == ( const CNtlNaviMatrix4& m4Val ) const
    return CompareArrays( m4Val ) == 0


bool CNtlNaviMatrix4.operator != ( const CNtlNaviMatrix4& m4Val ) const
    return CompareArrays( m4Val ) != 0


CNtlNaviMatrix4 CNtlNaviMatrix4.operator - const
    return CNtlNaviMatrix4( -m_fDAElem[0][0], -m_fDAElem[0][1], -m_fDAElem[0][2], -m_fDAElem[0][3], -m_fDAElem[1][0], -m_fDAElem[1][1], -m_fDAElem[1][2], -m_fDAElem[1][3], -m_fDAElem[2][0], -m_fDAElem[2][1], -m_fDAElem[2][2], -m_fDAElem[2][3], -m_fDAElem[3][0], -m_fDAElem[3][1], -m_fDAElem[3][2], -m_fDAElem[3][3] )


CNtlNaviMatrix4 CNtlNaviMatrix4.operator * ( float fVal ) const
    return CNtlNaviMatrix4( m_fDAElem[0][0] * fVal, m_fDAElem[0][1] * fVal, m_fDAElem[0][2] * fVal, m_fDAElem[0][3] * fVal, m_fDAElem[1][0] * fVal, m_fDAElem[1][1] * fVal, m_fDAElem[1][2] * fVal, m_fDAElem[1][3] * fVal, m_fDAElem[2][0] * fVal, m_fDAElem[2][1] * fVal, m_fDAElem[2][2] * fVal, m_fDAElem[2][3] * fVal, m_fDAElem[3][0] * fVal, m_fDAElem[3][1] * fVal, m_fDAElem[3][2] * fVal, m_fDAElem[3][3] * fVal )


CNtlNaviMatrix4 CNtlNaviMatrix4.operator / ( float fVal ) const
    if fabsf( fVal ) <= NAVI_ZERO_THRESHOLD:
        return CNtlNaviMatrix4( NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX, NAVI_FLT_MAX )


    fVal = 1. / fVal

    return CNtlNaviMatrix4( m_fDAElem[0][0] * fVal, m_fDAElem[0][1] * fVal, m_fDAElem[0][2] * fVal, m_fDAElem[0][3] * fVal, m_fDAElem[1][0] * fVal, m_fDAElem[1][1] * fVal, m_fDAElem[1][2] * fVal, m_fDAElem[1][3] * fVal, m_fDAElem[2][0] * fVal, m_fDAElem[2][1] * fVal, m_fDAElem[2][2] * fVal, m_fDAElem[2][3] * fVal, m_fDAElem[3][0] * fVal, m_fDAElem[3][1] * fVal, m_fDAElem[3][2] * fVal, m_fDAElem[3][3] * fVal )


CNtlNaviMatrix4 CNtlNaviMatrix4.operator + ( const CNtlNaviMatrix4& m4Val ) const
    return CNtlNaviMatrix4( m_fDAElem[0][0] + m4Val.m_fDAElem[0][0], m_fDAElem[0][1] + m4Val.m_fDAElem[0][1], m_fDAElem[0][2] + m4Val.m_fDAElem[0][2], m_fDAElem[0][3] + m4Val.m_fDAElem[0][3], m_fDAElem[1][0] + m4Val.m_fDAElem[1][0], m_fDAElem[1][1] + m4Val.m_fDAElem[1][1], m_fDAElem[1][2] + m4Val.m_fDAElem[1][2], m_fDAElem[1][3] + m4Val.m_fDAElem[1][3], m_fDAElem[2][0] + m4Val.m_fDAElem[2][0], m_fDAElem[2][1] + m4Val.m_fDAElem[2][1], m_fDAElem[2][2] + m4Val.m_fDAElem[2][2], m_fDAElem[2][3] + m4Val.m_fDAElem[2][3], m_fDAElem[3][0] + m4Val.m_fDAElem[3][0], m_fDAElem[3][1] + m4Val.m_fDAElem[3][1], m_fDAElem[3][2] + m4Val.m_fDAElem[3][2], m_fDAElem[3][3] + m4Val.m_fDAElem[3][3] )


CNtlNaviMatrix4 CNtlNaviMatrix4.operator - ( const CNtlNaviMatrix4& m4Val ) const
    return CNtlNaviMatrix4( m_fDAElem[0][0] - m4Val.m_fDAElem[0][0], m_fDAElem[0][1] - m4Val.m_fDAElem[0][1], m_fDAElem[0][2] - m4Val.m_fDAElem[0][2], m_fDAElem[0][3] - m4Val.m_fDAElem[0][3], m_fDAElem[1][0] - m4Val.m_fDAElem[1][0], m_fDAElem[1][1] - m4Val.m_fDAElem[1][1], m_fDAElem[1][2] - m4Val.m_fDAElem[1][2], m_fDAElem[1][3] - m4Val.m_fDAElem[1][3], m_fDAElem[2][0] - m4Val.m_fDAElem[2][0], m_fDAElem[2][1] - m4Val.m_fDAElem[2][1], m_fDAElem[2][2] - m4Val.m_fDAElem[2][2], m_fDAElem[2][3] - m4Val.m_fDAElem[2][3], m_fDAElem[3][0] - m4Val.m_fDAElem[3][0], m_fDAElem[3][1] - m4Val.m_fDAElem[3][1], m_fDAElem[3][2] - m4Val.m_fDAElem[3][2], m_fDAElem[3][3] - m4Val.m_fDAElem[3][3] )


CNtlNaviMatrix4 CNtlNaviMatrix4.operator * ( const CNtlNaviMatrix4& m4Val ) const
    return CNtlNaviMatrix4( m_fDAElem[0][0] * m4Val.m_fDAElem[0][0] + m_fDAElem[0][1] * m4Val.m_fDAElem[1][0] + m_fDAElem[0][2] * m4Val.m_fDAElem[2][0] + m_fDAElem[0][3] * m4Val.m_fDAElem[3][0], m_fDAElem[0][0] * m4Val.m_fDAElem[0][1] + m_fDAElem[0][1] * m4Val.m_fDAElem[1][1] + m_fDAElem[0][2] * m4Val.m_fDAElem[2][1] + m_fDAElem[0][3] * m4Val.m_fDAElem[3][1], m_fDAElem[0][0] * m4Val.m_fDAElem[0][2] + m_fDAElem[0][1] * m4Val.m_fDAElem[1][2] + m_fDAElem[0][2] * m4Val.m_fDAElem[2][2] + m_fDAElem[0][3] * m4Val.m_fDAElem[3][2], m_fDAElem[0][0] * m4Val.m_fDAElem[0][3] + m_fDAElem[0][1] * m4Val.m_fDAElem[1][3] + m_fDAElem[0][2] * m4Val.m_fDAElem[2][3] + m_fDAElem[0][3] * m4Val.m_fDAElem[3][3], m_fDAElem[1][0] * m4Val.m_fDAElem[0][0] + m_fDAElem[1][1] * m4Val.m_fDAElem[1][0] + m_fDAElem[1][2] * m4Val.m_fDAElem[2][0] + m_fDAElem[1][3] * m4Val.m_fDAElem[3][0], m_fDAElem[1][0] * m4Val.m_fDAElem[0][1] + m_fDAElem[1][1] * m4Val.m_fDAElem[1][1] + m_fDAElem[1][2] * m4Val.m_fDAElem[2][1] + m_fDAElem[1][3] * m4Val.m_fDAElem[3][1], m_fDAElem[1][0] * m4Val.m_fDAElem[0][2] + m_fDAElem[1][1] * m4Val.m_fDAElem[1][2] + m_fDAElem[1][2] * m4Val.m_fDAElem[2][2] + m_fDAElem[1][3] * m4Val.m_fDAElem[3][2], m_fDAElem[1][0] * m4Val.m_fDAElem[0][3] + m_fDAElem[1][1] * m4Val.m_fDAElem[1][3] + m_fDAElem[1][2] * m4Val.m_fDAElem[2][3] + m_fDAElem[1][3] * m4Val.m_fDAElem[3][3], m_fDAElem[2][0] * m4Val.m_fDAElem[0][0] + m_fDAElem[2][1] * m4Val.m_fDAElem[1][0] + m_fDAElem[2][2] * m4Val.m_fDAElem[2][0] + m_fDAElem[2][3] * m4Val.m_fDAElem[3][0], m_fDAElem[2][0] * m4Val.m_fDAElem[0][1] + m_fDAElem[2][1] * m4Val.m_fDAElem[1][1] + m_fDAElem[2][2] * m4Val.m_fDAElem[2][1] + m_fDAElem[2][3] * m4Val.m_fDAElem[3][1], m_fDAElem[2][0] * m4Val.m_fDAElem[0][2] + m_fDAElem[2][1] * m4Val.m_fDAElem[1][2] + m_fDAElem[2][2] * m4Val.m_fDAElem[2][2] + m_fDAElem[2][3] * m4Val.m_fDAElem[3][2], m_fDAElem[2][0] * m4Val.m_fDAElem[0][3] + m_fDAElem[2][1] * m4Val.m_fDAElem[1][3] + m_fDAElem[2][2] * m4Val.m_fDAElem[2][3] + m_fDAElem[2][3] * m4Val.m_fDAElem[3][3], m_fDAElem[3][0] * m4Val.m_fDAElem[0][0] + m_fDAElem[3][1] * m4Val.m_fDAElem[1][0] + m_fDAElem[3][2] * m4Val.m_fDAElem[2][0] + m_fDAElem[3][3] * m4Val.m_fDAElem[3][0], m_fDAElem[3][0] * m4Val.m_fDAElem[0][1] + m_fDAElem[3][1] * m4Val.m_fDAElem[1][1] + m_fDAElem[3][2] * m4Val.m_fDAElem[2][1] + m_fDAElem[3][3] * m4Val.m_fDAElem[3][1], m_fDAElem[3][0] * m4Val.m_fDAElem[0][2] + m_fDAElem[3][1] * m4Val.m_fDAElem[1][2] + m_fDAElem[3][2] * m4Val.m_fDAElem[2][2] + m_fDAElem[3][3] * m4Val.m_fDAElem[3][2], m_fDAElem[3][0] * m4Val.m_fDAElem[0][3] + m_fDAElem[3][1] * m4Val.m_fDAElem[1][3] + m_fDAElem[3][2] * m4Val.m_fDAElem[2][3] + m_fDAElem[3][3] * m4Val.m_fDAElem[3][3] )


CNtlNaviMatrix4& CNtlNaviMatrix4.operator *= ( float fVal )
    m_fDAElem[0][0] *= fVal
    m_fDAElem[0][1] *= fVal
    m_fDAElem[0][2] *= fVal
    m_fDAElem[0][3] *= fVal
    m_fDAElem[1][0] *= fVal
    m_fDAElem[1][1] *= fVal
    m_fDAElem[1][2] *= fVal
    m_fDAElem[1][3] *= fVal
    m_fDAElem[2][0] *= fVal
    m_fDAElem[2][1] *= fVal
    m_fDAElem[2][2] *= fVal
    m_fDAElem[2][3] *= fVal
    m_fDAElem[3][0] *= fVal
    m_fDAElem[3][1] *= fVal
    m_fDAElem[3][2] *= fVal
    m_fDAElem[3][3] *= fVal

    return *self


CNtlNaviMatrix4& CNtlNaviMatrix4.operator /= ( float fVal )
    if fabsf( fVal ) <= NAVI_ZERO_THRESHOLD:
        MakeInvalid()
    else:
        fVal = 1. / fVal

        m_fDAElem[0][0] *= fVal
        m_fDAElem[0][1] *= fVal
        m_fDAElem[0][2] *= fVal
        m_fDAElem[0][3] *= fVal
        m_fDAElem[1][0] *= fVal
        m_fDAElem[1][1] *= fVal
        m_fDAElem[1][2] *= fVal
        m_fDAElem[1][3] *= fVal
        m_fDAElem[2][0] *= fVal
        m_fDAElem[2][1] *= fVal
        m_fDAElem[2][2] *= fVal
        m_fDAElem[2][3] *= fVal
        m_fDAElem[3][0] *= fVal
        m_fDAElem[3][1] *= fVal
        m_fDAElem[3][2] *= fVal
        m_fDAElem[3][3] *= fVal

    return *self


CNtlNaviMatrix4& CNtlNaviMatrix4.operator += ( const CNtlNaviMatrix4& m4Val )
    m_fDAElem[0][0] += m4Val.m_fDAElem[0][0]
    m_fDAElem[0][1] += m4Val.m_fDAElem[0][1]
    m_fDAElem[0][2] += m4Val.m_fDAElem[0][2]
    m_fDAElem[0][3] += m4Val.m_fDAElem[0][3]

    m_fDAElem[1][0] += m4Val.m_fDAElem[1][0]
    m_fDAElem[1][1] += m4Val.m_fDAElem[1][1]
    m_fDAElem[1][2] += m4Val.m_fDAElem[1][2]
    m_fDAElem[1][3] += m4Val.m_fDAElem[1][3]

    m_fDAElem[2][0] += m4Val.m_fDAElem[2][0]
    m_fDAElem[2][1] += m4Val.m_fDAElem[2][1]
    m_fDAElem[2][2] += m4Val.m_fDAElem[2][2]
    m_fDAElem[2][3] += m4Val.m_fDAElem[2][3]

    m_fDAElem[3][0] += m4Val.m_fDAElem[3][0]
    m_fDAElem[3][1] += m4Val.m_fDAElem[3][1]
    m_fDAElem[3][2] += m4Val.m_fDAElem[3][2]
    m_fDAElem[3][3] += m4Val.m_fDAElem[3][3]

    return *self


CNtlNaviMatrix4& CNtlNaviMatrix4.operator -= ( const CNtlNaviMatrix4& m4Val )
    m_fDAElem[0][0] -= m4Val.m_fDAElem[0][0]
    m_fDAElem[0][1] -= m4Val.m_fDAElem[0][1]
    m_fDAElem[0][2] -= m4Val.m_fDAElem[0][2]
    m_fDAElem[0][3] -= m4Val.m_fDAElem[0][3]

    m_fDAElem[1][0] -= m4Val.m_fDAElem[1][0]
    m_fDAElem[1][1] -= m4Val.m_fDAElem[1][1]
    m_fDAElem[1][2] -= m4Val.m_fDAElem[1][2]
    m_fDAElem[1][3] -= m4Val.m_fDAElem[1][3]

    m_fDAElem[2][0] -= m4Val.m_fDAElem[2][0]
    m_fDAElem[2][1] -= m4Val.m_fDAElem[2][1]
    m_fDAElem[2][2] -= m4Val.m_fDAElem[2][2]
    m_fDAElem[2][3] -= m4Val.m_fDAElem[2][3]

    m_fDAElem[3][0] -= m4Val.m_fDAElem[3][0]
    m_fDAElem[3][1] -= m4Val.m_fDAElem[3][1]
    m_fDAElem[3][2] -= m4Val.m_fDAElem[3][2]
    m_fDAElem[3][3] -= m4Val.m_fDAElem[3][3]

    return *self


CNtlNaviMatrix4& CNtlNaviMatrix4.operator *= ( const CNtlNaviMatrix4& m4Val )
    *self = *self * m4Val

    return *self


def CNtlNaviMatrix3() -> "CNtlNaviMatrix4.operator":
    return CNtlNaviMatrix3( m_fDAElem[0][0], m_fDAElem[0][1], m_fDAElem[0][2], m_fDAElem[1][0], m_fDAElem[1][1], m_fDAElem[1][2], m_fDAElem[2][0], m_fDAElem[2][1], m_fDAElem[2][2] )


CNtlNaviMatrix4.operator float* ( void )
    return m_fSAElem


CNtlNaviMatrix4.operator const float* const
    return m_fSAElem


def __operator__2a__(fVal1, m4Val2) -> "CNtlNaviMatrix4":
    return m4Val2 * fVal1


def __operator__2f__(fVal1, m4Val2) -> "CNtlNaviMatrix4":
    return m4Val2 / fVal1


def __operator__2a__(v4Val1, m4Val2) -> "CNtlNaviVector4":
    pVal = v4Val1

    return CNtlNaviVector4( pVal[0] * m4Val2.m_fDAElem[0][0] + pVal[1] * m4Val2.m_fDAElem[1][0] + pVal[2] * m4Val2.m_fDAElem[2][0] + pVal[3] * m4Val2.m_fDAElem[3][0], pVal[0] * m4Val2.m_fDAElem[0][1] + pVal[1] * m4Val2.m_fDAElem[1][1] + pVal[2] * m4Val2.m_fDAElem[2][1] + pVal[3] * m4Val2.m_fDAElem[3][1], pVal[0] * m4Val2.m_fDAElem[0][2] + pVal[1] * m4Val2.m_fDAElem[1][2] + pVal[2] * m4Val2.m_fDAElem[2][2] + pVal[3] * m4Val2.m_fDAElem[3][2], pVal[0] * m4Val2.m_fDAElem[0][3] + pVal[1] * m4Val2.m_fDAElem[1][3] + pVal[2] * m4Val2.m_fDAElem[2][3] + pVal[3] * m4Val2.m_fDAElem[3][3] )


def __operator__2a__(m4Val1, v4Val2) -> "CNtlNaviVector4":
    pVal = v4Val2

    return CNtlNaviVector4( m4Val1.m_fDAElem[0][0] * pVal[0] + m4Val1.m_fDAElem[0][1] * pVal[1] + m4Val1.m_fDAElem[0][2] * pVal[2] + m4Val1.m_fDAElem[0][3] * pVal[3], m4Val1.m_fDAElem[1][0] * pVal[0] + m4Val1.m_fDAElem[1][1] * pVal[1] + m4Val1.m_fDAElem[1][2] * pVal[2] + m4Val1.m_fDAElem[1][3] * pVal[3], m4Val1.m_fDAElem[2][0] * pVal[0] + m4Val1.m_fDAElem[2][1] * pVal[1] + m4Val1.m_fDAElem[2][2] * pVal[2] + m4Val1.m_fDAElem[2][3] * pVal[3], m4Val1.m_fDAElem[3][0] * pVal[0] + m4Val1.m_fDAElem[3][1] * pVal[1] + m4Val1.m_fDAElem[3][2] * pVal[2] + m4Val1.m_fDAElem[3][3] * pVal[3] )


def CompareArrays(self, m4Val) -> "int":
    return memcmp( m_fSAElem, m4Val.m_fSAElem, len(float)*16 )
