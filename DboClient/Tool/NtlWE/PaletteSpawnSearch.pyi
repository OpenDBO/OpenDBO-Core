# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSpawnSearch.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSpawnSearch.h` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)
from Spawn import *  # noqa: F403 (it is fine)

class CPaletteSpawnSearch(CDialog):
    def DECLARE_DYNAMIC(self, arg1):

        class ESPAWNLIST(IntEnum):
            ESPAWNLIST_FIELD_NUMBER = 0
            ESPAWNLIST_INDEX = auto()
            ESPAWNLIST_NAME = auto()
            ESPAWNLIST_LEVEL = auto()
            ESPAWNLIST_POSITION = auto()
            ESPAWNLIST_NEST_COUNT = auto()
            ESPAWNLIST_COOL_TIME = auto()
            ESPAWNLIST_MOVE_TYPE = auto()
            ESPAWNLIST_WANDER_RANGE = auto()
            ESPAWNLIST_MOVE_RANGE = auto()
            ESPAWNLIST_DELAY_TIME = auto()
            ESPAWNLIST_PATH_INDEX = auto()
            ESPAWNLIST_SPAWN_GROUP_INDEX = auto()
            ESPAWNLIST_PLAY_SCRIPT_INDEX = auto()
            ESPAWNLIST_PLAY_SCRIPT_SCENE_INDEX = auto()
            ESPAWNLIST_AI_SCRIPT_INDEX = auto()
            ESPAWNLIST_AI_SCRIPT_SCENE_INDEX = auto()

            ESPAWNLIST_NUM = auto()

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7107(IntEnum):
        IDD = IDD_SPAWN_SEARCH

    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...
    def OnLvnItemchangedPathlist(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnLvnItemchangedSpawnList(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnCbnSelchangeListOption(self) -> "afx_msg void": ...
    def RefreshSpawnList(self) -> "RwBool": ...
    def RefreshSpawnListItem(self, iItem, pSpawn) -> "VOID": ...
    def RefreshSpawnCount(self) -> "VOID": ...
    def ReFreshModification(self) -> "VOID": ...
    def InsertNode(self, _FieldNum, _Index, Name, _SpawnLvl, _Pos, pData=None) -> "VOID": ...

    # public:  (we are all consenting adults here)
    self.m_AscendingSortFlags = [None] * ESPAWNLIST_NUM  # was RwBool[ESPAWNLIST_NUM]
    self.m_SpawnListOptionCombo: "CComboBox" = None
    self.m_SpawnList: "CListCtrl" = None
    self.m_StrMinLvl: "CString" = None
    self.m_StrMaxLvl: "CString" = None
    self.m_StrSpawnIndex: "CString" = None
    self.m_StrSpawnCountInfo: "CString" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedCreate(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedDelete(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLvnColumnclickSpawnList(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnSortData(self, _Index) -> "RwBool": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPortal(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_strFieldNumber: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strIndex: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strNestCount: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strCoolTime: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strWanderRange: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strMoveRange: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strDelayTime: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strPathIndex: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strSpawnGroupIdx: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strPlayScriptIdx: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strPlayScriptSceneIdx: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_cbMoveType: "CComboBox" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedIndexOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedNestCountOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCoolTimeOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedMoveTypeOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedWanderRangeOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedMoveRangeOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedDelayTimeOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPathIndexOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedSpawnGroupIdxOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPlayscriptIdxOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPlayscriptSceneIdxOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedAllOk(self) -> "afx_msg void": ...
    def OnBnClickedAiscriptIdxOk(self) -> "afx_msg void": ...
    def OnBnClickedAiscriptSceneIdxOk(self) -> "afx_msg void": ...
    self.m_strAIScriptIdx: "CString" = None
    self.m_strAIScriptSceneIdx: "CString" = None
    def OnBnClickedExportSpawnList(self) -> "afx_msg void": ...
    def OnBnClickedExportRuleOut(self) -> "afx_msg void": ...
