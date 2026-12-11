# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlLoadingController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlLoadingController.cpp` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlLoadingController.cpp
# Author		: JeongHo,Rho
# Copyright	: (주)NTL
# Date			: 2007. 2. 13
# Abstract		:
#
# Desc         :
#
from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlLoadingController import *  # noqa: F403 (it is fine)



def GetInstance(self) -> "CNtlLoadingController":
    clInstance: "CNtlLoadingController" = None
    return &clInstance
