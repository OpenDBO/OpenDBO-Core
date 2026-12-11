# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/ConsoleDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/ConsoleDialog.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Resource import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from CommandEdit import *  # noqa: F403 (it is fine)

# CConsoleDialog 대화 상자입니다.

class CConsoleDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):

        self.m_Command: "CString" = None
    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum2692(IntEnum):
        IDD = IDD_CONSOLE

    def OnInitDialog(self) -> "BOOL": ...


    def GetCommand(self) -> "TCHAR":
        return m_Command
    def CancelCommand(self) -> None:
        OnCancel()
    def SetCommand(self, pCommand) -> None:
        m_Command = pCommand
        m_Command.AppendChar( '\n' )
        OnOK()

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_EditCommand: "CCommandEdit" = None
