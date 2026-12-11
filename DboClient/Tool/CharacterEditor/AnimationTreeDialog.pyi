# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/AnimationTreeDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/AnimationTreeDialog.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CAnimAssetDlg 대화 상자입니다.

class CAnimationTreeDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum9586(IntEnum):
        IDD = IDD_ANIMASSETDLG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    self.m_AnimAssetTreeCtrl: "CTreeCtrl" = None

    def UpdateTree(self, pDboApp) -> None: ...


    def DeleteToolAnimData(self, hItem) -> None: ...
    def DeleteRecursiveToolAnimData(self, hItem) -> None: ...

    def OnTvnSelchangedTree2(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...
