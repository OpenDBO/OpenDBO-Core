# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DboScriptLinkDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DboScriptLinkDef.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboScriptLinkDef.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 5. 26
# Abstract		: DBO 의 스크립트 링크 테이블의 정의된 ID들
#
# Desc         :
#

# #ifndef __DBO_SCRIPT_LINK_DEF_H___  (preprocessor? i barely know her)
__DBO_SCRIPT_LINK_DEF_H___ = True

# 연결된 컨텐츠의 타입
class eScriptLinkType(IntEnum):
    eLINKTYPE_TENKAICHIBUDOKAI = 0
    eLINKTYPE_TIMEMACHINEQUEST = auto()
    eLINKTYPE_RANKBATTLE = auto()

    eLINKTYPE_NUMS = auto()
    eLINKTYPE_INVALID = 0xFF

# 천하제일무도회의 액션 넘버
class eTenKaichiBudokaiAction(IntEnum):
    eBUDOKAI_NEWSMAIN = 0  #/< 소식지 NEWS 메인을 연다.
    eBUDOKAI_REQUEST = auto()  #/< 신청서 UI를 본다.
    eBUDOKAI_TOURNAMENT = auto()  #/< 토너먼트 대진표 보기
    eBUDOKAI_HTML = auto()  #/< 공용 HTML 열기
    eBUDOKAI_CLOSE = auto()  #/< 인터페이스 닫기

    eBUDOKAI_NUMS = auto()
    eBUDOKAI_INVALID = 0xFF

# #endif
