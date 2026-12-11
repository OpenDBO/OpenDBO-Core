# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/NtlScriptEncrypter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/MrPoPo/NtlScriptEncrypter.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI

# ConfigOptions.xml of the client (DboGlobal LoadConfigOptions)
@dataclass  # was a struct
class _SConfigData:
    self.strAddr: "CString" = None  #/< op ip, the auth server
    self.dwPort: "DWORD" = None  #/< op port
    self.strBugTrapServerIP: "CString" = None  #/< BUGTRAP ip
    self.dwBugTrapServerPort: "DWORD" = None  #/< BUGTRAP port
    self.strBugTrapFolder: "CString" = None  #/< BUGTRAP folder
    self.strLocalize: "CString" = None  #/< localize folder, the language of the client

#
# \ingroup MrPoPo
# \brief Loads and saves the client ConfigOptions.xml
#
# \date 2008-07-31
# \author agebreak
class CNtlScriptEncrypter:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def LoadConfigOption(self, pConfigData, szFileName) -> "BOOL": ...
    def SaveConfigOption(self, pConfigData, szFileName) -> "BOOL": ...
