# -*- coding: utf-8 -*-
"""
DboClient/Client/Localize/StringLocalConverter_LocalBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Localize/StringLocalConverter_LocalBase.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: StringLocalConverter_LocalBase.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 12. 19
# Abstract		:
#
# Desc			:

# pragma once: Python only imports a module once, so this is now a feature

class CStringLocalConverter_LocalBase:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    def LocalStringCovert(self, pwcOutput, pwcText) -> None:
        pass
