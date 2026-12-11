# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLLauncherDevMaster.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLLauncherDevMaster.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLLauncherDevMaster.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


#////////////////////////////////////////////////////////////////////////
#
# CDLLauncherDevMaster
#
#////////////////////////////////////////////////////////////////////////


class CDLLauncherDevMaster:
    # protected:  (we are all consenting adults here)
    self.m_bNoCheckPatchServerEnable: "bool" = None
    self.m_bNoCheckIntegrityServerEnable: "bool" = None
    self.m_bOfflineModeEnable: "bool" = None

    # public:  (we are all consenting adults here)
    def __init__(self):
        m_bNoCheckPatchServerEnable = False
        m_bNoCheckIntegrityServerEnable = False
        m_bOfflineModeEnable = False
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def Load(self, strPath) -> "bool": ...

    def IsNoCheckPatchServerEnable(self) -> "bool": ...
    def IsNoCheckIntegrityServerEnable(self) -> "bool": ...

    # When enabled, the launcher skips the online server-config/version-list/patch
    # steps entirely and goes straight to the idle screen so the client can be
    # started locally without a reachable patch server.
    def IsOfflineModeEnable(self) -> "bool": ...


g_clDLLaucherDevMaster: "CDLLauncherDevMaster" = None
