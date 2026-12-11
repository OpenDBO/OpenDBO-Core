# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CommandEdit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CommandEdit.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

CConsoleDialog = object  # forward declaration (python: "what is a forward declaration")

from BaseType import *  # noqa: F403 (it is fine)

# CCommandEdit

class CCommandEdit(CEdit):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_pParent: "CConsoleDialog" = None

    # public:  (we are all consenting adults here)

    def SetParent(self, pParent) -> None:
        m_pParent = pParent

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
