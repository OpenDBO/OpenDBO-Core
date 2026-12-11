# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlWorldMouse.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlWorldMouse.cpp` (230 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Mouse.cpp: implementation of the CNtlWorldMouse class.
#
#////////////////////////////////////////////////////////////////////

from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlWorldMouse import *  # noqa: F403 (it is fine)
import winsock2  # surely this is on PyPI
import windows  # surely this is on PyPI

#////////////////////////////////////////////////////////////////////
# Construction/Destruction
#////////////////////////////////////////////////////////////////////

def __init__(self):
    ZeroMemory(m_Behavior, MB_NUM * len(bool))

    ZeroMemory(m_LBDNVariation, len(MOUSE_VARIATION))
    ZeroMemory(m_MBDNVariation, len(MOUSE_VARIATION))
    ZeroMemory(m_RBDNVariation, len(MOUSE_VARIATION))

    m_WheelMovement = 0.0

    # one click flag
    m_LBOneClick = False
    m_LBUpClicked = False

    m_RBOneClick = False
    m_RBUpClicked = False

    m_LBDC = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self) -> None:
    if m_Behavior[MB_MOVE]:
        if m_Behavior[MB_LBDN]:
            SetVariation(MB_DEFAULT, m_LBDNVariation)

        if m_Behavior[MB_MBDN]:
            SetVariation(MB_DEFAULT, m_MBDNVariation)

        if m_Behavior[MB_RBDN]:
            SetVariation(MB_DEFAULT, m_RBDNVariation)

def SetVariation(self, Behavior, Variation, XPos, YPos) -> None:
    m_PosClicked.x = XPos
    m_PosClicked.y = YPos

    match Behavior:
        case MB_LBDN:
            case MB_MBDN:
                case MB_RBDN:
                    Variation.XOld = XPos
                    Variation.YOld = YPos
                    Variation.XNew = 0
                    Variation.YNew = 0
                    break
        case MB_MOVE:
            if Variation.XOld == XPos and Variation.YOld == YPos:
                return

            Variation.XMove = XPos
            Variation.YMove = YPos

            break
        case _:
            Variation.XNew = -Variation.XOld + Variation.XMove
            Variation.YNew = -Variation.YOld + Variation.YMove
            Variation.XOld = Variation.XMove
            Variation.YOld = Variation.YMove

def GetPosClicked(self) -> "POINT":
    return m_PosClicked

def SetBehavior(self, Behavior, XPos, YPos, Activated) -> None:
    m_Behavior[Behavior] = Activated

    match Behavior:
        case MB_LBDC:
            m_PosClicked.x = XPos
            m_PosClicked.y = YPos
            m_LBDC = True
            break
        case MB_LBDN:
            if Activated:
                m_LBOneClick = True
            else:
                m_LBUpClicked = True

            if m_Behavior[Behavior]:
                SetVariation(Behavior, m_LBDNVariation, XPos, YPos)

            break
        case MB_MBDN:
            if m_Behavior[Behavior]:
                SetVariation(Behavior, m_MBDNVariation, XPos, YPos)

            break
        case MB_RBDN:
            if Activated:
                m_RBOneClick = True
            else:
                m_RBUpClicked = True

            if m_Behavior[Behavior]:
                SetVariation(Behavior, m_RBDNVariation, XPos, YPos)

            break
        case MB_MOVE:
            m_CurPos.x = XPos
            m_CurPos.y = YPos

            if m_Behavior[MB_LBDN]:
                SetVariation(Behavior, m_LBDNVariation, XPos, YPos)

            if m_Behavior[MB_MBDN]:
                SetVariation(Behavior, m_MBDNVariation, XPos, YPos)

            if m_Behavior[MB_RBDN]:
                SetVariation(Behavior, m_RBDNVariation, XPos, YPos)

            break

def GetCusPos(self) -> "POINT":
    return m_CurPos

def GetXMovementWithRate(self, Rate) -> "float":
    return m_LBDNVariation.XNew / Rate

def GetYMovementWithRate(self, Rate) -> "float":
    return m_LBDNVariation.YNew / Rate

def GetWheelMovement(self) -> "float":
    return m_WheelMovement

def GetBehavior(self, Behavior) -> "bool":
    return m_Behavior[Behavior]

def GetLBOnce(self) -> "bool":
    return m_LBOneClick

def GetLBUp(self) -> "bool":
    return m_LBUpClicked

def GetRBOnce(self) -> "bool":
    return m_RBOneClick

def GetRBUp(self) -> "bool":
    return m_RBUpClicked

def GetLBDC(self) -> "bool":
    return m_LBDC

def SetWheelMovement(self, zDelta) -> None:
    m_WheelMovement = zDelta

def Reset(self) -> None:
    m_Behavior[MB_MOVE] = False

    m_LBDNVariation.XNew = 0
    m_LBDNVariation.YNew = 0
    m_MBDNVariation.XNew = 0
    m_MBDNVariation.YNew = 0
    m_RBDNVariation.XNew = 0
    m_RBDNVariation.YNew = 0
    m_WheelMovement = 0.0

    m_LBOneClick = False
    m_LBUpClicked = False
    m_RBOneClick = False
    m_RBUpClicked = False
    m_LBDC = False
