# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/MTDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/MTDef.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _MTDEF_H  (preprocessor? i barely know her)
_MTDEF_H = True

# WINDOW NAME
MT_WINDOW_NAME = L"DBO Model Tool v1.3.1"

# 애니메이션 폴더 정의
PATH_ANIM_HUMAN_FEMALE = L"\\character\\animation_humanfemale\\"
PATH_ANIM_HUMAN_MALE = L"\\character\\animation_humanmale\\"
PATH_ANIM_MAJIN_FEMALE = L"\\character\\animation_majinfemale\\"
PATH_ANIM_MAJIN_MALE = L"\\character\\animation_majinmale\\"
PATH_ANIM_NAMEK = L"\\character\\animation_namek\\"
PATH_ANIM_MOB = L"\\character\\animation_mob\\"
PATH_ANIM_NPC = L"\\character\\animation_npc\\"

# 한 애니메이션의 최대 HitEvent 개수
MAX_HIT_EVENT_COUNT = 16

# #endif
