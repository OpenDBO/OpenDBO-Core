# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SideDialogDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SideDialogDefine.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# Dilaog의 인덱스와 겹치지 않도록 주의한다
class eSideDialogType(IntEnum):
    SDIALOG_FIRST = 500


    # 기본적으로 상황이 맞다면 항상 보여줘야할 다이얼로그
    SDIALOG_DEFAULT_FIRST = SDIALOG_FIRST

    SDIALOG_RANKBATTLE_INFO = SDIALOG_DEFAULT_FIRST  #/< 랭크배틀 정보창
    SDIALOG_BUDOKAI_MINORMATCH_INFO = auto()  #/< 천하제일 무도회 예선정보창
    SDIALOG_BUDOKAI_MAJORMATCH_INFO = auto()  #/< 천하제일 무도회 본선정보창
    SDIALOG_BUDOKAI_FINALMATCH_INFO = auto()  #/< 천하제일 무도회 결선정보창
    SDIALOG_QUEST_INDICATOR = auto()  #/< 기본 퀘스트 인디케이터
    SDIALOG_TMQ_STATUS = auto()  #/< TMQ 상태 진행창
    SDIALOG_SCRAMBLE_STATUS = auto()  #/< 도장 쟁탈 진행창
    SDIALOG_SCS_AUTOCHECK = auto()  #/< AutoCheck 진행창
    SDIALOG_CCBD_STATUS = auto()
    SDIALOG_DWC_STATUS = auto()

    SDIALOG_DEFAULT_LAST = SDIALOG_DWC_STATUS


    # Event Dialog
    SDIALOG_EVENT_FIRST = auto()

    SDIALOG_SCOUTER_PC_VIEWER = SDIALOG_EVENT_FIRST  #/< 스카우터 PC 장비보기

    SDIALOG_EVENT_LAST = SDIALOG_SCOUTER_PC_VIEWER


    # 유저의 조작에 의해 화면에 그려지는 다이얼로그
    SDIALOG_NORMAL_FIRST = SDIALOG_EVENT_LAST  #/< 이곳에 다이얼로그가 정의될 때까지
    #SDIALOG_NORMAL_FIRST,

    SDIALOG_NORMAL_LAST = SDIALOG_NORMAL_FIRST


    SDIALOG_LAST = SDIALOG_NORMAL_LAST

    SDIALOG_UNKNOWN = auto()  #/< 잘못된 다이얼로그 인덱스

# side dialog attribute
dSDA_NONE = 0x00000000
dSDA_INDEPENDENTLY = 0x00000001 ///< 다른 사이드 다이얼로그와 자리에 대한 영향을 서로 주지 않는다
dSDA_FREE_Y_POSITION = 0x00000002 ///< 사이드 다이얼로그에 의해서 Y좌표를 조정하지 않고 본래 다이얼로그의 높이로 조절한다

# side dialog default font color
SIDE_DIALOG_FONT_GREEN_COLOR_RED = 131
SIDE_DIALOG_FONT_GREEN_COLOR_GREEN = 255
SIDE_DIALOG_FONT_GREEN_COLOR_BLUE = 143
SIDE_DIALOG_FONT_GREEN_COLOR = RGB(SIDE_DIALOG_FONT_GREEN_COLOR_RED,SIDE_DIALOG_FONT_GREEN_COLOR_GREEN,SIDE_DIALOG_FONT_GREEN_COLOR_BLUE)

SIDE_DIALOG_FONT_YELLOW_COLOR_RED = 253
SIDE_DIALOG_FONT_YELLOW_COLOR_GREEN = 243
SIDE_DIALOG_FONT_YELLOW_COLOR_BLUE = 107
SIDE_DIALOG_FONT_YELLOW_COLOR = RGB(SIDE_DIALOG_FONT_YELLOW_COLOR_RED,SIDE_DIALOG_FONT_YELLOW_COLOR_GREEN,SIDE_DIALOG_FONT_YELLOW_COLOR_BLUE)
