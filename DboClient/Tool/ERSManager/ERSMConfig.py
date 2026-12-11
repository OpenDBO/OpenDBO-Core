# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSManager/ERSMConfig.py

Python module, lovingly hand-ported from `DboClient/Tool/ERSManager/ERSMConfig.cpp` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ERSMConfig import *  # noqa: F403 (it is fine)
from ERSMDef import *  # noqa: F403 (it is fine)

def __init__(self):
    m_nRunTime = 30  #/< 디폴트 30분
    m_nSMTPRunTime = 3 * 60  #/< 디폴트 3시간

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ReadConfig(self, strFileName) -> "bool":
    USES_CONVERSION

    if strFileName.empty():
        return False

    Create()

    if(not Load(RCASTstrFileName.c_str()) return False; str strRoot = "ESM_CONFIG/"; str strElemERSFolder = strRoot + "ERS_FOLDER"; str strElemERSMRuntime = strRoot + "ERSM_RUNTIME"; str strElemSMTPID = strRoot + "SMTP_ID"; return True; }
