# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/LoginGuiGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/LoginGuiGroup.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: LoginGuiGroup.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 20
# Abstract		: DBO Login stage gui group.
#
# Desc         :
#


# #ifndef __LOGIN_GUI_GROUP_H__  (preprocessor? i barely know her)
__LOGIN_GUI_GROUP_H__ = True

CLogoGui = object  # forward declaration (python: "what is a forward declaration")
CLogInGui = object  # forward declaration (python: "what is a forward declaration")
CMsgBoxGui = object  # forward declaration (python: "what is a forward declaration")
CContractGui = object  # forward declaration (python: "what is a forward declaration")

class CLogInGuiGroup:
    # private:  (we are all consenting adults here)

    self.m_pLogoGui: "CLogoGui" = None

    self.m_pContractGui: "CContractGui" = None

    self.m_pLogin: "CLogInGui" = None


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

# #endif
