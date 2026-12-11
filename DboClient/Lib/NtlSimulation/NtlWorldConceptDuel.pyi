# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptDuel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptDuel.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlWorldConceptDuel.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 15
# Abstract		:
#
# Desc			: 도장 비무전 월드 컨셉

# pragma once: Python only imports a module once, so this is now a feature

# simulation
from NtlWorldConceptController import *  # noqa: F403 (it is fine)

class CNtlWorldConceptDuel(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
