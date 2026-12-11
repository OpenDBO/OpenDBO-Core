# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SideIconDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SideIconDefine.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class eSideIconType(IntEnum):
    SIDEICON_HINT = auto()  #/< 힌트 아이콘
    SIDEICON_DBC = auto()  #/< 드래곤볼 수집 아이콘
    SIDEICON_RB = auto()  #/< 랭크배틀 아이콘
    SIDEICON_DOREPAIR = auto()  #/< 수리요구 아이콘
    SIDEICON_TUTORIAL = auto()  #/< 튜토리얼 아이콘
    SIDEICON_CAUTION = auto()  #/< 경고 아이콘
    SIDEICON_BUDOKAI = auto()  #/< 천하제일무도회 아이콘
    SIDEICON_PETITION = auto()  #/< Petition 아이콘
    SIDEICON_GM = auto()  #/< GM 아이콘
    SIDEICON_DOJO = auto()  #/< 도장 사이드 아이콘
    SIDEICON_NETPY = auto()  #/< NetPy 사이드 아이콘
    SIDEICON_HLS = auto()
    SIDEICON_WAGU = auto()
    SIDEICON_EVENT_WAGU = auto()
    SIDEICON_GIFT = auto()  #/< Gift Shop(Wagu Point) 사이드 아이콘
    SIDEICON_DYNAMIC_FIELD = auto()  #/< Dynamic Field (World Boss event) side icon
    SIDEICON_DBSCRAMBLE = auto()  #/< Dragonball scramble side icon
    SIDEICON_DWC = auto()  #/< Dragon World Challenge side icon (tw 0x11)

    SIDEICON_NUMS = auto()
    INVALID_SIDEICON = auto()

class eSideViewType(IntEnum):
    SIDEVIEW_HINT_HELP = auto()  #/< 헬프 힌트 뷰
    SIDEVIEW_HINT_GUIDE = auto()  #/< 가이드 힌트 뷰
    SIDEVIEW_HINT_STRING = auto()  #/< 문자열 알림 뷰
    SIDEVIEW_DBC = auto()  #/< 드래곤볼 수집 알림 뷰
    SIDEVIEW_RB = auto()  #/< 랭크배틀 뷰
    SIDEVIEW_DOREPAIR = auto()  #/< 수리요구 뷰
    SIDEVIEW_TUTORIAL = auto()  #/< 튜토리얼 뷰
    SIDEVIEW_CAUTION = auto()  #/< 경고 뷰
    SIDEVIEW_BUDOKAI = auto()  #/< 천하제일무도회 뷰
    SIDEVIEW_PETITION = auto()  #/< Petition 뷰
    SIDEVIEW_GM = auto()  #/< GM 뷰
    SIDEVIEW_DOJO = auto()  #/< 도장 뷰
    SIDEVIEW_NETPY = auto()  #/< NetPy 뷰
    SIDEVIEW_HLS = auto()
    SIDEVIEW_WAGU = auto()
    SIDEVIEW_EVENT_WAGU = auto()
    SIDEVIEW_GIFT = auto()  #/< Gift Shop(Wagu Point) 뷰
    SIDEVIEW_DYNAMIC_FIELD = auto()  #/< Dynamic Field (World Boss event) progress view
    SIDEVIEW_DWC = auto()  #/< Dragon World Challenge view

    SIDEVIEW_NUMS = auto()
    INVALID_SIDEVIEW = auto()

# 드래곤볼 컬렉션의 사이드 아이콘 상태
class eDBCSideIconType(IntEnum):
    E_ICON_NO_SEASON = auto()  #/< 드래곤볼 수집 기간이 아닐때
    E_ICON_SEASON = auto()  #/< 드래곤볼 수집 기간일때
    E_ICON_COLLECT = auto()  #/< 드래곤볼 수집을 완료 했을때

class eNetPySideViewType(IntEnum):
    E_NETPY_INFO = auto()  #/< 현재 NetPy 상태 표시
    E_NETPY_NOTIFY = auto()  #/< NetPy 획득 알림 표시


# 사이드 아이콘 우선순위 ////////////////////////////////////////////////////////////////////
# 우선 순위가 낮을수록 오른쪽에 출력된다.
dSIDEICON_PRIORITY_DEFAULT = 50
dSIDEICON_PRIORITY_CAUTION = 25
dSIDEICON_PRIORITY_TUTORIAL = 0
