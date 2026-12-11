# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SpawnMergeDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/SpawnMergeDlg.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CSpawnMergeDlg 대화 상자입니다.

from NtlSpawnMergeManager import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)

class CSpawnMergeDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum397(IntEnum):
        IDD = IDD_SPAWN_MERGE

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnBnClickedOk(self) -> "afx_msg void": ...

    def UpdatePathListCtrl(self, pPathListMergeContainer, pListCtrl, bUseCheckBox) -> None: ...

    def TestSpawnMergeReady(self) -> "BOOL": ...
    def TestSpawnMergeFileExist(self, strFolderName, strNPCSpawnFileName, strMOBSpawnFileName, strPath4ToolFileName) -> "BOOL": ...

    def GetMergeArea(self, pbboxMergeDst, pbboxMergeSrc) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    self.m_strNPCSpawnFileNameDst: "CString" = None
    self.m_strMOBSpawnFileNameDst: "CString" = None
    self.m_strPath4ToolFileNameDst: "CString" = None

    self.m_strNPCSpawnFileNameSrc: "CString" = None
    self.m_strMOBSpawnFileNameSrc: "CString" = None
    self.m_strPath4ToolFileNameSrc: "CString" = None

    self.m_SpawnMergeContainerNPCDst: "CNtlSpawnMergeContainer" = None
    self.m_SpawnMergeContainerMOBDst: "CNtlSpawnMergeContainer" = None
    self.m_PathListMergeContainerDst: "CNtlPathListMergeContainer" = None

    self.m_SpawnMergeContainerNPCSrc: "CNtlSpawnMergeContainer" = None
    self.m_SpawnMergeContainerMOBSrc: "CNtlSpawnMergeContainer" = None
    self.m_PathListMergeContainerSrc: "CNtlPathListMergeContainer" = None

    self.m_bboxMergeDst: "RwBBox" = None
    self.m_bboxMergeSrc: "RwBBox" = None

    self.m_ListCtrlDst: "CListCtrl" = None
    self.m_ListCtrlSrc: "CListCtrl" = None

    self.m_bMergeSpawn: "RwBool" = None
    self.m_bMergeSpawnPath: "RwBool" = None
