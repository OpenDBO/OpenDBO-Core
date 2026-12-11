# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSceneManagerFactroy.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSceneManagerFactroy.cpp` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLSceneManagerFactory import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)


CNtlPLSceneManager* CNtlPLSceneManagerFactory.m_pSceneManager = None

def GetInstance(self) -> "CNtlPLSceneManager":
    return m_pSceneManager

def ActiveSceneManager(self, pSceneManager) -> None:
    NTL_PRE(pSceneManager)

    m_pSceneManager = pSceneManager
