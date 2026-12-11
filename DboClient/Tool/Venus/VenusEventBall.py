# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusEventBall.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusEventBall.cpp` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusEventBall.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..venuseventball import *  # noqa: F403 (it is fine)

from VenusVisualManager import *  # noqa: F403 (it is fine)
from VenusConfig import *  # noqa: F403 (it is fine)

def __init__(self, pEntity, vTargetPosition):
    m_fLifeTime = 0.

    m_pEntity = pEntity

    m_vTargetPosition = vTargetPosition

def __del__(self):
    CVenusVisualManager.GetInstance().DeleteEventEffect(m_pEntity)


#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fElapsedTime) -> "RwBool":
    m_fLifeTime += fElapsedTime
    if m_fLifeTime > CVenusConfig.GetInstance().m_fEventBallLifeTime:
        return False

    matWorld = m_pEntity.GetMatrix()

    RwV3d vTargetDirection, vBallDirection, vDirection
    m_vTargetPosition.y = 1.0
    vTargetDirection = m_vTargetPosition - *RwMatrixGetPos(matWorld)

    fLength = RwV3dLength(vTargetDirection)
    if fLength < 0.5:
        return False

    RwV3dNormalize(vTargetDirection, vTargetDirection)
    vTargetDirection *= m_fLifeTime * fElapsedTime * CVenusConfig.GetInstance().m_fEventBallSpeed

    #vBallDirection = *RwMatrixGetAt(&matWorld);
    vBallDirection = ZeroAxis
    vDirection = vBallDirection + vTargetDirection
    RwV3dNormalize(vDirection, vDirection)

    vPosition = m_pEntity.GetPosition()

    *RwMatrixGetAt(matWorld) = vDirection
    RwV3dCrossProduct(RwMatrixGetRight(matWorld), VEC_Y, RwMatrixGetAt(matWorld))
    RwV3dCrossProduct(RwMatrixGetUp(matWorld), RwMatrixGetAt(matWorld), RwMatrixGetRight(matWorld))

    vDirection *= CVenusConfig.GetInstance().m_fEventBallSpeed * fElapsedTime
    vPosition += vDirection
    *RwMatrixGetPos(matWorld) = vPosition

    m_pEntity.SetMatrix(matWorld)
    m_pEntity.Update(fElapsedTime)

    return True


#------------------------------------------------------------------
#	FuncName	: Render
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Render(self) -> "RwBool":
    m_pEntity.Render()
    return True
