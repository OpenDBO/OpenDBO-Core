# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/MTScriptData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/MTScriptData.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _MTSCRIPTDATA_H  (preprocessor? i barely know her)
_MTSCRIPTDATA_H = True

from NtlPLCharacter import *  # noqa: F403 (it is fine)

#/ 스크립트의 내용을 저장하는 구조체
@dataclass  # was a struct
class SMTScriptData:
    self.m_sClumpFileName: "str" = None  #/< 사용되는 Clump 파일명
    self.m_BoneScaledata = [None] * MAX_NUM_BONES  # was SBoneScaleData[MAX_NUM_BONES]  #/< Bone의 정보를 담고있는 구조체 배열
    self.m_nBoneNum: "RwInt32" = None  #/< Bone의 개수

    # todo. Anim 관련 데이터 설정 필요

    def __init__(self):
        m_sClumpFileName = ""
        ZeroMemory(m_BoneScaledata, len(m_BoneScaledata))
        m_nBoneNum = 0


# #endif
