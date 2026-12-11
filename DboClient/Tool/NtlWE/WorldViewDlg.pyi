# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/WorldViewDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/WorldViewDlg.h` (159 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

dWORLD_VIEW_TOP_MARGIN = (25)

CGamePropVisibleDlg = object  # forward declaration (python: "what is a forward declaration")

class EBLOCK_MODE(IntEnum):
    EBLOCK_MODE_NONE = 0
    EBLOCK_MODE_BLOCK = 1
    EBLOCK_MODE_SECTOR = 2
    EBLOCK_MODE_FIELD = 3

class CWorldViewDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum3332(IntEnum):
        IDD = IDD_WORLD_VIEW

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    def CreateWorldViewResource(self) -> None: ...
    def DestoryWorldViewResource(self) -> None: ...

    def Render(self) -> None: ...
    def RenderMainView(self) -> None: ...
    def UpdateMainView(self) -> None: ...

    def IsSelectEmpty(self) -> "RwBool": ...

    def GetBlockMode(self) -> "RwInt32": ...
    def GetBlockSize(self) -> "RwInt32": ...

    def GetSelectBlockMidPos(self) -> "RwV3d": ...
    def GetSelectBlockPos(self, pvSup, pvInf) -> "RwBool": ...
    def GetSelectBlockNum(self, piNumX, piNumY) -> "RwBool": ...

    def ResetSelectBlock(self) -> None: ...

    def SetGuideBlock(self, bGuide) -> None:
        m_BtnBlock.SetCheck(bGuide)
        UpdateData(False)
    def GetGuideBlock(self) -> "RwBool":
        UpdateData(True)
        return m_BtnBlock.GetCheck()
    def SetGuideSector(self, bGuide) -> None:
        m_BtnSector.SetCheck(bGuide)
        UpdateData(False)
    def GetGuideSector(self) -> "RwBool":
        UpdateData(True)
        return m_BtnSector.GetCheck()
    def SetGuideField(self, bGuide) -> None:
        m_BtnField.SetCheck(bGuide)
        UpdateData(False)
    def GetGuideField(self) -> "RwBool":
        UpdateData(True)
        return m_BtnField.GetCheck()

    def ApplyFieldProp(self, pNtlFieldProp, eNtlFieldPropID) -> None: ...
    def ApplyBlockProp(self, pNtlBlockProp, eNtlBlockPropID) -> None: ...

    # protected:  (we are all consenting adults here)
    def IsMouseOut(self) -> "RwBool": ...

    def SetRwIm3DVertex(self, pRwIm3DVertex, fX, fY, fZ, fU, fV, a, r, g, b) -> None: ...

    def RenderMainViewBBox(self, fRenderSize, pCamera, bRender, bRenderSelected, RwUInt32) -> None: ...

    def RenderBlockBBox(self, bSelected, bboxRender, uiFlags) -> None: ...
    def RenderSectorBBox(self, bSelected, bboxRender, uiFlags) -> None: ...
    def RenderFieldBBox(self, bSelected, bboxRender, uiFlags) -> None: ...

    def RenderBlockTightBBox(self, fRenderSize, pCamera, bRender, a, r, g, b, bWire, bSelectedRender, aS, rS, gS, bS, bWireS) -> None: ...

    def RenderVisibleProp(self, uiVisibleProp, pBBox, fSize) -> None: ...

    def RenderRwBBox(self, pRwTexture, pRwBBoxBlock, fWrapU, fWrapV, a, r, g, b, fHeight=0.0) -> None: ...

    def UpdateSelectBlock(self, pvP1, pvP2) -> None: ...

    def CalcSelectBlock(self, pRwBoxOut, pRwBoxIn, iBlockSize) -> None: ...

    def CursorIntersectionWorld(self, bClipView, pvCollPos=None, pfDist=None) -> "RwBool": ...
    def CursorIntersectionPlane(self, bClipView, pvCollPos=None, pfDist=None) -> "RwBool": ...
    def PixelRayIntersectionWorld(self, pvPixelPos, pvCollPos=None, pfDist=None) -> "RwBool": ...
    def PixelRayIntersectionPlane(self, pvPixelPos, pvCollPos=None, pfDist=None) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    self.m_pRpWorld: "RpWorld" = None
    self.m_pRwCamera: "RwCamera" = None
    self.m_pRpLight: "RpLight" = None

    self.m_pRwTexCamera: "RwTexture" = None
    self.m_pRwTexWorldMap: "RwTexture" = None
    self.m_pRwTexWorldTile: "RwTexture" = None
    self.m_pRwTexWorldTileSelect: "RwTexture" = None
    self.m_pRwTexWorldLoading: "RwTexture" = None

    self.m_aRwIm3DVertex = [None] * 4  # was RwIm3DVertex[4]

    self.m_vCameraPos: "RwV3d" = None
    self.m_fCameraScale: "RwReal" = None

    self.m_vMouseMoveStart: "RwV3d" = None
    self.m_vMouseMoveEnd: "RwV3d" = None

    self.m_vMouseSelectStart: "RwV3d" = None
    self.m_vMouseSelectEnd: "RwV3d" = None

    self.m_bboxWorld: "RwBBox" = None

    self.m_bboxSelectBlock: "RwBBox" = None
    self.m_bboxSelectBlockBlock: "RwBBox" = None
    self.m_bboxSelectBlockSector: "RwBBox" = None
    self.m_bboxSelectBlockField: "RwBBox" = None

    self.m_BtnField: "CButton" = None
    self.m_BtnSector: "CButton" = None
    self.m_BtnBlock: "CButton" = None
    self.m_BtnActive: "CButton" = None
    self.m_BtnPropVisible: "CButton" = None

    self.m_CBBoxSelect: "CComboBox" = None

    self.m_pGamePropVisibleDlg: "CGamePropVisibleDlg" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedBtnLoadWorldMap(self) -> "afx_msg void": ...
    def OnBnClickedBtnSaberCamera(self) -> "afx_msg void": ...

    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...

    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...

    def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
    def OnActivate(self, nState, pWndOther, bMinimized) -> "afx_msg void": ...

    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnRButtonUp(self, nFlags, point) -> "afx_msg void": ...

    def OnCbnSelchangeComboSelect(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp(self) -> "afx_msg void": ...

    def SetGamePropVisible(self, bVisible) -> None: ...
