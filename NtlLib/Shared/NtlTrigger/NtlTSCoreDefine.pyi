# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSCoreDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSCoreDefine.h` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTLTSCORETDEFINE_H_  (preprocessor? i barely know her)
_NTLTSCORETDEFINE_H_ = True

import list  # surely this is on PyPI

#
# Code position trace

LINE_IMP = lambda l: #l
LINE = lambda l: LINE_IMP( l )
# #if defined(_MSC_VER)
TS_CODE_TRACE = lambda : "[" __FILE__ "] [" __FUNCTION__ "] [" LINE( __LINE__ ) "]"
# #else
# gcc/clang: __FUNCTION__ is a variable, not a string literal, so it cannot be concatenated.
TS_CODE_TRACE = lambda : "[" __FILE__ "] [" LINE( __LINE__ ) "]"
# #endif


#
# Result types


NTL_TSRESULT = unsigned int

NTL_TSRESULT_TYPE_SUCCESS = (0x00000000) // 성공
NTL_TSRESULT_TYPE_ERROR = (0x10000000) // 프로그램적인 실패

NTL_TSRESULT_TYPE_COND_CAN_PROGRESS = (0x00000001) // 조건 검사에서 조건은 만족하지 못했지만 앞으로 만족할 가능성 있음
NTL_TSRESULT_TYPE_COND_CANT_PROGRESS = (0x00000002) // 조건 검사에서 앞으로 조건 검사를 해도 무조건 False 가 나오는 상황


#
# Trigger system entity type

# Invalid entity type
NTL_TSENTITY_TYPE_INVALID = (0xffffffff)

# Event ( 0x00000000 <= Range < 0x0FFFFFFF )
NTL_TSENTITY_TYPE_EVENT_BEGIN = (0x00000000)
NTL_TSENTITY_TYPE_EVENT_NEXT = (NTL_TSENTITY_TYPE_EVENT_BEGIN+1)
NTL_TSENTITY_TYPE_EVENT_END = (0x0FFFFFFF)

# Condition ( 0x10000000 <= Range < 0x1FFFFFFF )
NTL_TSENTITY_TYPE_COND_BEGIN = (0x10000000)
NTL_TSENTITY_TYPE_COND_NEXT = (NTL_TSENTITY_TYPE_COND_BEGIN+1)
NTL_TSENTITY_TYPE_COND_END = (0x1FFFFFFF)

# Action ( 0x20000000 <= Range < 0x2FFFFFFF )
NTL_TSENTITY_TYPE_ACT_BEGIN = (0x20000000)
NTL_TSENTITY_TYPE_ACT_NEXT = (NTL_TSENTITY_TYPE_ACT_BEGIN+1)
NTL_TSENTITY_TYPE_ACT_END = (0x2FFFFFFF)

# Container ( 0x30000000 <= Range < 0x3FFFFFFF )
NTL_TSENTITY_TYPE_CONT_BEGIN = (0x30000000)
NTL_TSENTITY_TYPE_CONT_NEXT = (NTL_TSENTITY_TYPE_CONT_BEGIN+1)
NTL_TSENTITY_TYPE_CONT_END = (0x3FFFFFFF)

# Group ( 0x40000000 <= Range < 0x4FFFFFFF )
NTL_TSENTITY_TYPE_GROUP_BEGIN = (0x40000000)
NTL_TSENTITY_TYPE_GROUP_NEXT = (NTL_TSENTITY_TYPE_GROUP_BEGIN+1)
NTL_TSENTITY_TYPE_GROUP_END = (0x4FFFFFFF)

# Trigger ( 0x50000000 <= Range < 0x5FFFFFFF )
NTL_TSENTITY_TYPE_TRIGGER_BEGIN = (0x50000000)
NTL_TSENTITY_TYPE_TRIGGER_NEXT = (NTL_TSENTITY_TYPE_TRIGGER_BEGIN+1)
NTL_TSENTITY_TYPE_TRIGGER_END = (0x5FFFFFFF)


#
# Trigger


NTL_TS_T_ID = unsigned short

NTL_TS_T_ID_INVALID = (0xFFFF)


#
# Trigger group


NTL_TS_TG_ID = unsigned char

NTL_TS_TG_ID_INVALID = (0xFF)


#
# Trigger container


NTL_TS_TC_ID = unsigned char

NTL_TS_TC_ID_INVALID = (0xFF)


#
# Trigger action


NTL_TS_TA_ID = unsigned char

NTL_TS_TA_ID_INVALID = (0xFF)


#
# Trigger Event
NTL_TS_EVENT_ID = unsigned int

NTL_TS_EVENT_ID_INVALID = (0xFFFFFFFF)


# #endif
