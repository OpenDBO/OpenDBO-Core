# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/IntegritySys.py

Python module, lovingly hand-ported from `DboClient/Tool/PatchServerManager/IntegritySys.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: IntegritySys.cpp
# Author		:
# Copyright		: (주)NTL
# Date			:
# Abstract		:
#
# Desc          :
#


from StdAfx import *  # noqa: F403 (it is fine)
from IntegritySys import *  # noqa: F403 (it is fine)
from MD5ChekSumErrCode import *  # noqa: F403 (it is fine)
from Log import *  # noqa: F403 (it is fine)
from PatchServerManager import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CIntegritySys
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def IsSkipFileOnChecksumBuild(self, szFileName, bFolder) -> "bool":
    wFileName = [None] * 4096  # was TCHAR[4096]
    if 0 == .MultiByteToWideChar( GetACP(), CP_ACP, szFileName, -1, wFileName, 4096 ):
        return False

    if theApp.GetPSMngConfig().HasIntegrityEntity( wFileName, bFolder ):
        return True

    return False

def OnEvent_ChecksumBuild(self, szFileName, returnCode) -> "bool":
    wFileName = [None] * 4096  # was TCHAR[4096]
    .MultiByteToWideChar( CP_ACP, 0, szFileName, -1, wFileName, 4096 )

    LOG_OUT( _T("The file, ") << wFileName << _T(", is integrited. the return code is ") << returnCode )

    return (CHECKSUM_SUCCESS == returnCode ? True : False)
