# -*- coding: utf-8 -*-
"""
DboClient/Client/Parser/DisplayParser.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Parser/DisplayParser.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DisplayPaser.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 20
# Abstract		: DBO gui displayer paser
#
# Desc         :
#


# #ifndef __DISPLAY_PARSER__  (preprocessor? i barely know her)
__DISPLAY_PARSER__ = True

from NtlTokenOption import *  # noqa: F403 (it is fine)

class CDisplayParser:
    # public:  (we are all consenting adults here)

    MapDataOption = dict

    # private:  (we are all consenting adults here)

    self.m_DataOption: "MapDataOption" = None

    def ParseUnicodeData(self, strFilename) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self, strDataFileName): ...

    def GetDataOptions(self) -> "MapDataOption":
        return m_DataOption

# #endif
