# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DialogPriority.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DialogPriority.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DialogPriority.h
# Author		: Hong SungBock
# Copyright		: (占쏙옙)NTL
# Date			: 2008. 2. 12
# Abstract		:
#
# Desc			: ���̾�α��� ������ �켱������ �����Ѵ�
# 큰 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占승댐옙
# 占쏙옙占쏙옙 : 0 ~ 65534
#
# �켱������ ������ ������ �����ξ� ���� ��������� �߰���
# 占쏙옙占쏙옙占싹듸옙占쏙옙 占싼댐옙

# pragma once: Python only imports a module once, so this is now a feature


dDIALOGPRIORITY_FLASH_PROLOG = 58000
dDIALOGPRIORITY_POPUP_MSGBOX = 56000
dDIALOGPRIORITY_MSGBOX = 55000
dDIALOGPRIORITY_CHANNEL_CHANGE = 54000
dDIALOGPRIORITY_ESCMENU = 53000
dDIALOGPRIORITY_NOTIFY = 50000

dDIALOGPRIORITY_BROADCAST_EMERGENCY = 49500

dDIALOGPRIORITY_HLSHOPBUY = 49101
dDIALOGPRIORITY_HLSHOP = 49100

dDIALOGPRIORITY_CINEMATIC = 49000

dDIALOGPRIORITY_BROADCAST_TS = 48500

dDIALOGPRIORITY_RANKBOARD = 48000
dDIALOGPRIORITY_WORLDMAP_QUEST_SEARCH = 47001
dDIALOGPRIORITY_WORLDMAP = 47000

dDIALOGPRIORITY_TB_TOURNEMENT = 46600
dDIALOGPRIORITY_TB_REQUEST = 46500
dDIALOGPRIORITY_TB_NEWS = 46400

dDIALOGPRIORITY_RESULT_NARRATION = 46300
dDIALOGPRIORITY_RESULT = 46200

dDIALOGPRIORITY_CALC_POPUP = 46000 // 占쏙옙占쏙옙

dDIALOGPRIORITY_PRIVATE_BUSINESS_PRICE = 45100 // 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 창

dDIALOGPRIORITY_EFDIALOG = 45000 // Entire Focusing Dialog
dDIALOGPRIORITY_EFDIALOG_BACKGROUND = 44999 // Entire Focusing Dialog backgound

dDIALOGPRIORITY_TBGAMBLERESULT = 40000 // õ������ ����ȸ �׺� ���â

dDIALOGPRIORITY_PRIVATE_BUSINESS = 35000 // 占쏙옙占쏙옙 창

dDIALOGPRIORITY_RPBONUS = 34000
dDIALOGPRIORITY_SKILLABILITY_SET = 33500 ///< 占쏙옙킬 占쏙옙占쏙옙티 占쏙옙占쏙옙 창

dDIALOGPRIORITY_MANIA_TIME_SET = 33250 ///< ���� �ŴϾ� Ÿ�� �缳�� â

dDIALOGPRIORITY_CHATTING_OPTION = 33155

dDIALOGPRIORITY_TUTORIAL_FOCUS = 33100

dDIALOGPRIORITY_MAINMENU = 33000

dDIALOGPRIORITY_SIDEICON_VIEW = 32997 // Hint views when mouse over side icons

dDIALOGPRIORITY_INVENTORY = 32995

dDIALOGPRIORITY_PORTAL = 32990

dDIALOGPRIORITY_DEFAULT = 32767

dDIALOGPRIORITY_QUICKSLOT = 32567

dDIALOGPRIORITY_PARTY_MENU = 32400

dDIALOGPRIORITY_SUBGAUGE = 32100
dDIALOGPRIORITY_CHATTING = 32000

dDIALOGPRIORITY_SIDEICON = 31000

dDIALOGPRIORITY_SIDE_DIALOG = 400

dDIALOGPRIORITY_BROADCAST_MININARRATION = 350

dDIALOGPRIORITY_CHAT_BALLOON = 300

dDIALOGPRIORITY_DROP_ITEM_INFO = 250
