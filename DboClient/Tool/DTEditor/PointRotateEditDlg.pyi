# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/PointRotateEditDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/PointRotateEditDlg.h` (119 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)

from NtlMath import *  # noqa: F403 (it is fine)

CNtlCamera = object  # forward declaration (python: "what is a forward declaration")

# CPointRotateEditDlg 대화 상자입니다.

class CPointRotateEditDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_pWorld: "RpWorld" = None
    self.m_pAmbient: "RpLight" = None
    self.m_pCamera: "CNtlCamera" = None

    self.m_pMClump: "RpClump" = None
    self.m_pAxisXClump: "RpClump" = None
    self.m_pAxisYClump: "RpClump" = None
    self.m_pAxisZClump: "RpClump" = None

    self.m_BackgroundColor: "RwRGBA" = None
    self.m_fGridScale: "RwReal" = None
    self.m_fGridIntervalScale: "RwReal" = None
    self.m_fAxisOffset: "RwReal" = None
    self.m_planeBox = [None] * 6  # was CNtlPlane[6]

    self.m_fMinDist: "RwReal" = None  # minimun distance.
    self.m_fMaxDist: "RwReal" = None  # maximun distance.
    self.m_fDist: "RwReal" = None  # camera 현재 거리.

    self.m_fMinPitch: "RwReal" = None  # camera min pitch.
    self.m_fMaxPitch: "RwReal" = None  # camera max pitch.
    self.m_fPitch: "RwReal" = None  # camera current pitch.
    self.m_fYaw: "RwReal" = None  # camera current yaw.
    self.m_fRoll: "RwReal" = None  # camera current roll;

    self.m_vUp: "RwV3d" = None
    self.m_matTrans: "RwMatrix" = None

    self.m_bLBtnClick: "RwBool" = None
    self.m_ptOldLBtnMouse: "CPoint" = None

    def CreateWorld(self) -> None: ...
    def CreateCamera(self, nWidth, nHeight) -> None: ...
    def CreateClump(self, filename) -> "RpClump": ...
    def CreateBoxPlane(self) -> None: ...

    def DestroyWorld(self) -> None: ...
    def DestroyCamera(self) -> None: ...

    def ResetCamera(self) -> None: ...

    def UpdateCamera(self) -> None: ...

    def AddPitch(self, fDeltaPitch) -> None: ...
    def AddYaw(self, fDeltaYaw) -> None: ...
    def ZoomInOut(self, fDelta) -> None: ...

    def Picking(self, fScreenPosX, fScreenPosY) -> None: ...
    def FindRotatePlaneSplitPoint(self, vAt, vSplit) -> "RwInt32": ...

    # rendering

    def AxisRender(self) -> None: ...
    def GridRender(self) -> None: ...
    def PlaneRender(self) -> None: ...
    def PointBoxRender(self, pPos, pColor, pWorldMatrix, fOffset) -> None: ...
    def SelectPointRender(self) -> None: ...

    # public:  (we are all consenting adults here)

    def CreateResouce(self) -> None: ...
    def Render(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum6843(IntEnum):
        IDD = IDD_POINTROTATEEDIT

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointrotateeditResetCamera(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_nGridNum: "int" = None
    # public:  (we are all consenting adults here)
    def OnEnChangePointrotateeditGridNum(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnEnKillfocusPointrotateeditGridNum(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_btnSnap: "CButton" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedPointrotateeditBack(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointrotateeditPointDirection(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointrotateeditInterpolation(self) -> "afx_msg void": ...
