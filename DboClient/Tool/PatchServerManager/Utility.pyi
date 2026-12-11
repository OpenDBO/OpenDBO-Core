# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/Utility.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/Utility.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: Utility.h
# Author		:
# Copyright	: (주)NTL
# Date			:
# Abstract		:
#
# Desc         :
#


# pragma once: Python only imports a module once, so this is now a feature


#////////////////////////////////////////////////////////////////////////
#
# Path
#
#////////////////////////////////////////////////////////////////////////


def AttachBackSlash(strString) -> None: ...


def GetSplitPath(strFullPath) -> "CString": ...


def GetSplitFileName(strFullPath) -> "CString": ...


#////////////////////////////////////////////////////////////////////////
#
# Directory
#
#////////////////////////////////////////////////////////////////////////


def MakeDirectory(strPath) -> "bool": ...


def DeleteDirectory(strDir) -> "bool": ...


def CopyDirectory(strSrc, strDest) -> "bool": ...


def MoveDirectory(strSrc, strDest) -> "bool": ...
