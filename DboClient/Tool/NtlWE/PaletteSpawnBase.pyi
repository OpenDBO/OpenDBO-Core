# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSpawnBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSpawnBase.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from SpawnMacro import *  # noqa: F403 (it is fine)
from Spawn import *  # noqa: F403 (it is fine)


class CPaletteSpawnBase(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum6119(IntEnum):
        IDD = IDD_SPAWN_BASE

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_CurSpawnPos: "CString" = None
    self.m_CurSpawnDir: "CString" = None
    self.m_CurSpawnMacro: "CString" = None
    self.m_CurSpawnInfo: "CString" = None

    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def Refresh(self, _SpawnPos, _SpawnDir, _SpawnMacro, pSpawn) -> "VOID": ...
