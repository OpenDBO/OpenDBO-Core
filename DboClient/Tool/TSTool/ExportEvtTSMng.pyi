# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/ExportEvtTSMng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/ExportEvtTSMng.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from DboTSCMain import *  # noqa: F403 (it is fine)


CTableContainer = object  # forward declaration (python: "what is a forward declaration")


class CExportEvtTSMng(CDboTSCMain):
    # protected:  (we are all consenting adults here)
    self.m_pTblContainer: "CTableContainer" = None


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Create(self, pTSPath, pTblContainer) -> "bool": ...


    # protected:  (we are all consenting adults here)
    def LoadEventMappers(self) -> "bool": ...
