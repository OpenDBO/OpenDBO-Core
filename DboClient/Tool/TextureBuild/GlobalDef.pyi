# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBuild/GlobalDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBuild/GlobalDef.h` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import windows  # surely this is on PyPI
import windowsx  # surely this is on PyPI
import string  # surely this is on PyPI
import vector  # surely this is on PyPI

class CGlobalVariable:
    # public:  (we are all consenting adults here)
    self.acRootPath = [None] * MAX_PATH  # was char[MAX_PATH]
    self.acProgPath = [None] * MAX_PATH  # was char[MAX_PATH]
