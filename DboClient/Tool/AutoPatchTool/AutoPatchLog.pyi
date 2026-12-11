# -*- coding: utf-8 -*-
"""
DboClient/Tool/AutoPatchTool/AutoPatchLog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/AutoPatchTool/AutoPatchLog.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: AutoPatchLog.h
# Author		: Jang HyungSuk
# Copyright	: (주)NTL
# Date			: 2008. 6. 28
# Abstract		: patch log
#
# Desc         :
#

# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI
import windows  # surely this is on PyPI
import time  # surely this is on PyPI


class CAutoPacthLog:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Out(self, pFileName, Log) -> None: ...
