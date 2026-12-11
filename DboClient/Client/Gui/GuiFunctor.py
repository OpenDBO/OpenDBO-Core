# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GuiFunctor.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GuiFunctor.cpp` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GuiFunctor import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGlobal import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)

# gui
##include "GuiUtil.h"
from position import *  # noqa: F403 (it is fine)

# dbo client
from DboGlobal import *  # noqa: F403 (it is fine)

def Calc3DPosTo2D(self, v3DPos, fHeight, vOffset, pResPos) -> "RwBool":
    sphere: "RwSphere" = None
    sphere.center.x = v3DPos.x
    sphere.center.y = v3DPos.y + fHeight
    sphere.center.z = v3DPos.z
    sphere.radius = 1.0

    if RwCameraFrustumTestSphere( CNtlPLGlobal.m_RwCamera, sphere ) == rwSPHEREOUTSIDE:
        return False

    v2dPoint: "RwV3d" = None
    pViewMatrix = RwCameraGetViewMatrix( CNtlPLGlobal.m_RwCamera )
    RwV3dTransformPoints( v2dPoint, sphere.center, 1, pViewMatrix )
    v2dPoint.x = ( v2dPoint.x / v2dPoint.z ) * GetDboGlobal().GetScreenWidth()
    v2dPoint.y = ( v2dPoint.y / v2dPoint.z ) * GetDboGlobal().GetScreenHeight()

    pResPos.x = ( v2dPoint.x + 0.5 )
    pResPos.y = ( v2dPoint.y + 0.5 )

    if vOffset:
        # 후에 재정리.
        #RwV3d*	pvCamera;
        #RwV3d	vResult;
        #pvCamera = RwMatrixGetPos( RwFrameGetMatrix( RwCameraGetFrame( CNtlPLGlobal::m_RwCamera ) ) );
        #RwV3dSubMacro( &vResult, &sphere.center, pvCamera );
        #RwReal	fDist = RwV3dLength( &vResult );

        pResPos.x += vOffset.x
        pResPos.y += vOffset.y

    return True

def GetDistanceFromAvatar(self, vDestPos) -> "RwReal":
    return CNtlMath.GetLength(GetNtlSLGlobal().GetSobAvatar().GetPosition(), vDestPos)

def GetDistanceFromCamera(self, vDestPos) -> "RwReal":
    return CNtlMath.GetLength(*GetNtlGameCameraManager().GetCameraPos(), vDestPos)

def ColorDecision(self, uiBase, uiLast, eDecision=BIG_IS_GOOD */, uiBasicColor=BASIC_STAT_COLOR */, uiGoodColor=GOOD_STAT_COLOR */, uiBadColor=BAD_STAT_COLOR */) -> "RwUInt32":
    if uiBase == uiLast:
        return uiBasicColor
    elif uiBase > uiLast:
        if eDecision == BIG_IS_GOOD:
            return uiBadColor
        else:
            return uiGoodColor
    else:
        if eDecision == BIG_IS_GOOD:
            return uiGoodColor
        else:
            return uiBadColor

def ColorDecisionF(self, fBase, fLast, eDecision=BIG_IS_GOOD */, uiBasicColor=BASIC_STAT_COLOR */, uiGoodColor=GOOD_STAT_COLOR */, uiBadColor=BAD_STAT_COLOR */) -> "RwUInt32":
    if fBase == fLast:
        return uiBasicColor
    elif fBase > fLast:
        if eDecision == BIG_IS_GOOD:
            return uiBadColor
        else:
            return uiGoodColor
    else:
        if eDecision == BIG_IS_GOOD:
            return uiGoodColor
        else:
            return uiBadColor
