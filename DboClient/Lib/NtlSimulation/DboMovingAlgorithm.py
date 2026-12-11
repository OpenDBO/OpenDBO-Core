# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboMovingAlgorithm.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboMovingAlgorithm.cpp` (355 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboMovingAlgorithm import *  # noqa: F403 (it is fine)

from NtlMath import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def Refresh(self, vClientDir, vClientPos, fClientSpeed, vServerDir, vServerPos, fServerSpeed, fAccelator, fLatencyTime) -> "RwBool":
    if not m_defPosList.empty():
        m_defPosList.clear()
    else:
        m_defPosList.reserve( 4 )

    m_defPosList.push_back( vClientPos )
    m_defPosList.push_back( vClientPos + vClientDir * fClientSpeed )
    m_defPosList.push_back( vServerPos + vServerDir * fServerSpeed * fLatencyTime + ( vServerDir * fAccelator * fLatencyTime * fLatencyTime ) / 2. )
    m_defPosList.push_back( m_defPosList[2] - ( vServerDir * fServerSpeed + vServerDir * fAccelator * fLatencyTime ) )

    return True

def Refresh(self, vPos0, vPos1, vPos2, vPos3) -> "RwBool":
    if not m_defPosList.empty():
        m_defPosList.clear()
    else:
        m_defPosList.reserve( 4 )

    m_defPosList.push_back( vPos0 )
    m_defPosList.push_back( vPos1 )
    m_defPosList.push_back( vPos2 )
    m_defPosList.push_back( vPos3 )

    return True

def GetMaxDistance(self) -> "RwReal":
    fA1 = m_defPosList[3].x - 3 * m_defPosList[2].x + 3 * m_defPosList[1].x - m_defPosList[0].x
    fB1 = 3 * m_defPosList[2].x - 6 * m_defPosList[1].x + 3 * m_defPosList[0].x
    fC1 = + 3 * m_defPosList[1].x - 3 * m_defPosList[0].x
    fD1 = m_defPosList[0].x

    fA2 = m_defPosList[3].z - 3 * m_defPosList[2].z + 3 * m_defPosList[1].z - m_defPosList[0].z
    fB2 = 3 * m_defPosList[2].z - 6 * m_defPosList[1].z + 3 * m_defPosList[0].z
    fC2 = + 3 * m_defPosList[1].z - 3 * m_defPosList[0].z
    fD2 = m_defPosList[0].z

    fMaxDist = sqrtf( (9. / 5.) * (fA1 * fA1 + fA2 * fA2) + (12. / 4.) * (fA1 * fB1 + fA2 * fB2) + (1. / 3.) * (6. * fA1 * fC1 + 4. * fB1 * fB1 + 6. * fA2 * fC2 + 4. * fB2 * fB2) + (4. / 2.) * (fB1 * fC1 + fB2 * fC2) + (fC1 * fC1 + fC2 * fC2) )

    return fMaxDist

def GetDirAndPos(self, fTimeRatio, vDir, vPos) -> None:
    vDir.x = GetDirX( fTimeRatio )
    vDir.z = GetDirZ( fTimeRatio )
    vDir.y = 0.

    RwV3dNormalize( vDir, vDir )

    vPos.x = GetPosX( fTimeRatio )
    vPos.z = GetPosZ( fTimeRatio )

def GetDirX(self, fTimeRatio) -> "RwReal":
    fA = m_defPosList[3].x - 3 * m_defPosList[2].x + 3 * m_defPosList[1].x - m_defPosList[0].x
    fB = 3 * m_defPosList[2].x - 6 * m_defPosList[1].x + 3 * m_defPosList[0].x
    fC = + 3 * m_defPosList[1].x - 3 * m_defPosList[0].x
    fD = m_defPosList[0].x

    return 3. * fA * (fTimeRatio * fTimeRatio) + 2 * fB * (fTimeRatio) + fC

def GetDirZ(self, fTimeRatio) -> "RwReal":
    fA = m_defPosList[3].z - 3 * m_defPosList[2].z + 3 * m_defPosList[1].z - m_defPosList[0].z
    fB = 3 * m_defPosList[2].z - 6 * m_defPosList[1].z + 3 * m_defPosList[0].z
    fC = + 3 * m_defPosList[1].z - 3 * m_defPosList[0].z
    fD = m_defPosList[0].z

    return 3. * fA * (fTimeRatio * fTimeRatio) + 2 * fB * (fTimeRatio) + fC

def GetPosX(self, fTimeRatio) -> "RwReal":
    fA = m_defPosList[3].x - 3 * m_defPosList[2].x + 3 * m_defPosList[1].x - m_defPosList[0].x
    fB = 3 * m_defPosList[2].x - 6 * m_defPosList[1].x + 3 * m_defPosList[0].x
    fC = + 3 * m_defPosList[1].x - 3 * m_defPosList[0].x
    fD = m_defPosList[0].x

    return ( fA * (fTimeRatio * fTimeRatio * fTimeRatio) + fB * (fTimeRatio * fTimeRatio) + fC * ( fTimeRatio ) + fD )

def GetPosZ(self, fTimeRatio) -> "RwReal":
    fA = m_defPosList[3].z - 3 * m_defPosList[2].z + 3 * m_defPosList[1].z - m_defPosList[0].z
    fB = 3 * m_defPosList[2].z - 6 * m_defPosList[1].z + 3 * m_defPosList[0].z
    fC = + 3 * m_defPosList[1].z - 3 * m_defPosList[0].z
    fD = m_defPosList[0].z

    return ( fA * (fTimeRatio * fTimeRatio * fTimeRatio) + fB * (fTimeRatio * fTimeRatio) + fC * ( fTimeRatio ) + fD )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_matHermite._11 = 2.
    m_matHermite._12 = -2.
    m_matHermite._13 = 1.
    m_matHermite._14 = 1.
    m_matHermite._21 = -3.
    m_matHermite._22 = 3.
    m_matHermite._23 = -2.
    m_matHermite._24 = -1.
    m_matHermite._31 = 0.
    m_matHermite._32 = 0.
    m_matHermite._33 = 1.
    m_matHermite._34 = 0.
    m_matHermite._41 = 1.
    m_matHermite._42 = 0.
    m_matHermite._43 = 0.
    m_matHermite._44 = 0.

    m_defNodeList.reserve( 255 )

    m_fMaxDist = 0.

def Init(self) -> None:
    m_defNodeList.clear()

    m_fMaxDist = 0.

def AddNodePos(self, pvPos) -> None:
    sSlplineData: "sSPLINE_DATA" = None

    sSlplineData.vPos.x = pvPos.x
    sSlplineData.vPos.y = pvPos.y
    sSlplineData.vPos.z = pvPos.z

    sSlplineData.vVel.x = 0.
    sSlplineData.vVel.y = 0.
    sSlplineData.vVel.z = 0.

    sSlplineData.fDist = 0.

    if m_defNodeList.empty():
        m_defNodeList.push_back( sSlplineData )

        m_fMaxDist = 0.
    else:
        nSize = m_defNodeList.size()

        vDistLen: "D3DXVECTOR3" = None
        vDistLen.x = m_defNodeList[nSize - 1].vPos.x - pvPos.x
        vDistLen.y = m_defNodeList[nSize - 1].vPos.y - pvPos.y
        vDistLen.z = m_defNodeList[nSize - 1].vPos.z - pvPos.z

        fDistLen = D3DXVec3Length( vDistLen )

        m_defNodeList[nSize - 1].fDist = fDistLen
        m_fMaxDist += m_defNodeList[nSize - 1].fDist

        m_defNodeList.push_back( sSlplineData )

def BuildSpline(self) -> "RwBool":
    nSize = m_defNodeList.size()

    if nSize < eBUILD_MIN_NODE_SIZE:
        return False

    for i in range(1, nSize - 1):
        vDistDir1 = m_defNodeList[i + 1].vPos - m_defNodeList[i].vPos
        D3DXVec3Normalize( vDistDir1, vDistDir1 )

        vDistDir2 = m_defNodeList[i - 1].vPos - m_defNodeList[i].vPos
        D3DXVec3Normalize( vDistDir2, vDistDir2 )

        m_defNodeList[i].vVel = vDistDir1 - vDistDir2
        D3DXVec3Normalize( m_defNodeList[i].vVel, m_defNodeList[i].vVel )

    m_defNodeList[0].vVel = GetStartVelocity( 0 )
    m_defNodeList[nSize - 1].vVel = GetEndVelocity( nSize - 1 )

    return True

def GetMaxDistance(self) -> "RwReal":
    return m_fMaxDist

def GetMoveDistRatio(self, fTime, fMoveDistRatio) -> "RwBool":
    nSize = m_defNodeList.size()

    if nSize < eBUILD_MIN_NODE_SIZE:
        fMoveDistRatio = 0.

        return False

    fDist = fTime * m_fMaxDist
    fCurDist = 0.

    i = 0
    while fCurDist + m_defNodeList[i].fDist < fDist and i < nSize - 2:
        fCurDist += m_defNodeList[i].fDist
        i += 1

    t = (fDist - fCurDist) / m_defNodeList[i].fDist

    if t < 0.00001:
        t = 0.
    if t > 0.99999:
        t = 1.

    fMoveDistRatio = t

    return True

def GetPosAndDir(self, fTime, vDir, vPos) -> "RwBool":
    nSize = m_defNodeList.size()

    if nSize < eBUILD_MIN_NODE_SIZE:
        return False

    fDist = fTime * m_fMaxDist
    fCurDist = 0.

    i = 0
    while fCurDist + m_defNodeList[i].fDist < fDist and i < nSize - 2:
        fCurDist += m_defNodeList[i].fDist
        i += 1

    t = (fDist - fCurDist) / m_defNodeList[i].fDist

    if t < 0.00001:
        t = 0.
    if t > 0.99999:
        t = 1.

    vStartVel = m_defNodeList[i].vVel * m_defNodeList[i].fDist
    vEndVel = m_defNodeList[i+1].vVel * m_defNodeList[i].fDist

    vDir = GetDirectionOnCubic( m_defNodeList[i].vPos, vStartVel, m_defNodeList[i+1].vPos, vEndVel, t )
    RwV3dNormalize( vDir, vDir )

    vPos = GetPositionOnCubic( m_defNodeList[i].vPos, vStartVel, m_defNodeList[i+1].vPos, vEndVel, t )

    return True

def GetStartVelocity(self, nIndex) -> "D3DXVECTOR3":
    vTemp = 3. * ( m_defNodeList[nIndex + 1].vPos - m_defNodeList[nIndex].vPos ) / m_defNodeList[nIndex].fDist
    return ( vTemp - m_defNodeList[nIndex + 1].vVel ) * 0.5

def GetEndVelocity(self, nIndex) -> "D3DXVECTOR3":
    vTemp = 3. * ( m_defNodeList[nIndex].vPos - m_defNodeList[nIndex - 1].vPos ) / m_defNodeList[nIndex - 1].fDist
    return ( vTemp - m_defNodeList[nIndex - 1].vVel ) * 0.5

def GetDirectionOnCubic(self, vStartPos, vStartVel, vEndPos, vEndVel, fTime) -> "RwV3d":
    mat: "D3DXMATRIX" = None

    mat._11 = vStartPos.x
    mat._12 = vStartPos.y
    mat._13 = vStartPos.z
    mat._14 = 0.
    mat._21 = vEndPos.x
    mat._22 = vEndPos.y
    mat._23 = vEndPos.z
    mat._24 = 0.
    mat._31 = vStartVel.x
    mat._32 = vStartVel.y
    mat._33 = vStartVel.z
    mat._34 = 0.
    mat._41 = vEndVel.x
    mat._42 = vEndVel.y
    mat._43 = vEndVel.z
    mat._44 = 0.

    mat = m_matHermite * mat

    D3DXVECTOR4 vTimeVector( 3. * fTime * fTime , 2. * fTime, 1., 0. )

    D3DXVec4Transform( vTimeVector, vTimeVector, mat )

    vResultDir: "RwV3d" = None

    vResultDir.x = vTimeVector.x
    vResultDir.y = vTimeVector.y
    vResultDir.z = vTimeVector.z

    return vResultDir

def GetPositionOnCubic(self, vStartPos, vStartVel, vEndPos, vEndVel, fTime) -> "RwV3d":
    mat: "D3DXMATRIX" = None

    mat._11 = vStartPos.x
    mat._12 = vStartPos.y
    mat._13 = vStartPos.z
    mat._14 = 0.
    mat._21 = vEndPos.x
    mat._22 = vEndPos.y
    mat._23 = vEndPos.z
    mat._24 = 0.
    mat._31 = vStartVel.x
    mat._32 = vStartVel.y
    mat._33 = vStartVel.z
    mat._34 = 0.
    mat._41 = vEndVel.x
    mat._42 = vEndVel.y
    mat._43 = vEndVel.z
    mat._44 = 0.

    mat = m_matHermite * mat

    D3DXVECTOR4 vTimeVector( fTime * fTime * fTime, fTime * fTime, fTime, 1. )

    D3DXVec4Transform( vTimeVector, vTimeVector, mat )

    vResultPos: "RwV3d" = None

    vResultPos.x = vTimeVector.x
    vResultPos.y = vTimeVector.y
    vResultPos.z = vTimeVector.z

    return vResultPos


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
