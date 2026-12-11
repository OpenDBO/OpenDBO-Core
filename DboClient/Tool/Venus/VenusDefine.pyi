# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusDefine.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceParticleSystem.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by NTL-inc CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************


# #ifndef _VENUS_DEFINE_H_  (preprocessor? i barely know her)
_VENUS_DEFINE_H_ = True

# Version 정보
VERSION_VENUS = "VENUS 9.7.29 by agebreak"

FRAME_FIX_FPS = 30.0 ///< Frame Fix 수치
PATH_TREE_XML = ".\\Tool\\VenusData\\" ///< 트리 XML 파일들이 보관되는 폴더 경로

def GetFileNameFromPath(strFilePath) -> "CString":
    nIndex = strFilePath.ReverseFind(L'\\')
    if nIndex:
        nLength = strFilePath.GetLength() - nIndex - 1
        strFilePath = strFilePath.Right(nLength)

    return strFilePath

# #endif
