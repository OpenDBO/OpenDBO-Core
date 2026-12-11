# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ClumpPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/ClumpPane.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from MTCharacterInfo import *  # noqa: F403 (it is fine)

CLUMP_CKBTN_CNT = 8

# CClumpPane form view
class CClumpPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum2127(IntEnum):
        IDD = IDD_CLUMPPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CClumpPane":
        return m_pInstance

    def SetClump(self, pClump) -> None: ...  #/< Clump를 설정한다.
    def GetEditClump(self) -> "CMTClump":  #/< 현재 Edit중인 Clump 객체를 반환한다.
        return m_pMTClump
    def SetEnable(self, bEnable) -> None: ...  #/< 활성화 유무를 선택한다.
    def Render(self) -> None: ...  #/< Clump 관련 정보를 Render한다.
    def DisplayInfo(self, pCharSet) -> None: ...  #/< Clump 관련 정보를 화면에 표시한다. (2D UI)


    # protected:  (we are all consenting adults here)
    def OnLoadClump(self, szClumpFileName) -> "RwBool": ...  #/< Clump 파일을 로딩한다.
    def OnSetCheckButtons(self, szAtomicName) -> None: ...  #/< 체크 버튼 상태를 설정한다.
    def DisplayAtomics(self) -> None: ...  #/< Atomic 정보를 리스트박스에 추가한다
    def RenderAtomicBB(self) -> None: ...  #/< 선택한 Atomic의 BB를 그린다.
    def SetEnableAllButtons(self, bEnable) -> None: ...  #/< 모든 버튼들의 Enable/Disable을 설정한다.
    def SetChangeAtomicFlag(self, eFlag, bEnable) -> None: ...  #/< 리스트박스에 설정된 aotmic들의 flag를 설정한다
    def SetShadowMapSize(self, szAtomicName) -> None: ...  #/< 콤보박스에 Atomic의 ShadowMap Size를 세팅한다.

    def SetEnvMap(self) -> None: ...  #/< 환경맵 설정을 확인한다.
    def SaveEnvMap(self) -> None: ...  #/< 환격맵 설정을 저장한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CClumpPane" = None
    self.m_pMTClump: "CMTClump" = None  #/< 현재 설정된 MTClump
    list m_vMTClump  #/< 생성된 MTClump 객체들을 보관하는 벡터(종료될때 한꺼번해 해제된다)

    self.m_bFlagSetModel: "bool" = None  #/< 다른 클래스에 모델에 세팅될때 사용한다.
    self.m_bToon: "bool" = None  #/< Clump에 Toon이 적용되어 있는지의 유무
    self.m_bFlagCkBtn = [None] * CLUMP_CKBTN_CNT  # was bool[CLUMP_CKBTN_CNT]  #/< 체크버튼들의 상태 적용을 위한 플래그

    # protected:  (we are all consenting adults here)
    self.m_editClumpName: "CMFCEditBrowseCtrl" = None
    self.m_listAtomic: "CListBox" = None
    self.m_btDelete: "CButton" = None
    self.m_btSave: "CButton" = None
    self.m_btSaveSplit: "CButton" = None
    self.m_ck2Side: "CButton" = None
    self.m_ck2SideEdge: "CButton" = None
    self.m_ckAlphaTest: "CButton" = None
    self.m_ckAlpha: "CButton" = None
    self.m_ckRender2Side: "CButton" = None
    self.m_ckCollision: "CButton" = None
    self.m_btSaveClump: "CButton" = None
    self.m_ckNotVisible: "CButton" = None
    self.m_ckDecalVisible: "CButton" = None
    self.m_ckShadowMap: "CButton" = None
    self.m_cbShadowMapResolution: "CComboBox" = None
    self.m_EdFrustum: "CEdit" = None
    self.m_sttFrustum: "CStatic" = None
    self.m_ckCameraCollision: "CButton" = None
    self.m_edEnvMap: "CMFCEditBrowseCtrl" = None
    self.m_cbEnv: "CComboBox" = None
    self.m_ckEmblemMark: "CButton" = None

    # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnEnChangeEditClumpName(self) -> "afx_msg void": ...
    def OnLbnSelchangeListAtomic(self) -> "afx_msg void": ...
    def OnBnClickedBtDelete(self) -> "afx_msg void": ...
    def OnBnClickedBtClumpSave(self) -> "afx_msg void": ...
    def OnBnClickedBtClumpSaveAll(self) -> "afx_msg void": ...
    def OnBnClickedCk2side(self) -> "afx_msg void": ...
    def OnBnClickedCk2sideEdge(self) -> "afx_msg void": ...
    def OnBnClickedApplyToon(self) -> "afx_msg void": ...
    def EnableApplyToon(self, bEnable) -> None: ...  #/< the button that gives toon data to the selected atomics
    def OnBnClickedCheckAlpha(self) -> "afx_msg void": ...
    def OnBnClickedCheckAlpha2(self) -> "afx_msg void": ...
    def OnBnClickedCheckAlpha3(self) -> "afx_msg void": ...
    def OnBnClickedCheckCollision(self) -> "afx_msg void": ...
    def OnBnClickedBtSaveclump(self) -> "afx_msg void": ...
    def OnBnClickedCheckNotVisible(self) -> "afx_msg void": ...
    def OnBnClickedCheckDecalVisible(self) -> "afx_msg void": ...
    def OnBnClickedCheckShadowmap(self) -> "afx_msg void": ...
    def OnBnClickedCheckEmblemMark(self) -> "afx_msg void": ...
    def OnCbnSelchangeCombo1(self) -> "afx_msg void": ...
    def OnEnChangeEdFrustum(self) -> "afx_msg void": ...
    def OnBnClickedCheckCameraCollision(self) -> "afx_msg void": ...
    def OnEnChangeEditEnvmap(self) -> "afx_msg void": ...
    def OnCbnSelchangeCbEnv(self) -> "afx_msg void": ...
