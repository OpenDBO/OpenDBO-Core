# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlDebug.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlDebug.h` (203 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlDebug.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 7. 28
# Abstract		: memory / debug wrapping(RenderWare Studio 참조).
#
# Desc         :
#

# #ifndef __NTL_DEBUG_H__  (preprocessor? i barely know her)
__NTL_DEBUG_H__ = True

from debugmacros import *  # noqa: F403 (it is fine)
from memoryhandler import *  # noqa: F403 (it is fine)


#
#
# \ingroup debugmacros
#
# debug 관련해서 renderware studio의 macro를 wrapping.
# debugmacors.h/cpp를 참조해 주세요.
# ASSERT 및 Function Profiler가 존재.
#

NTL_HEX = lambda a: RWS_HEX(a)
NTL_DEC = lambda a: RWS_DEC(a)
NTL_FIX = lambda a, b: RWS_FIX(a, b)
NTL_LEX = lambda a: RWS_LEX(a)
NTL_VALIDSTRING = lambda a: RWS_VALIDSTRING(a)


##define NTL_DEBUGSTREAM_WARN(a)			RWS_DEBUGSTREAM_WARN(a)
##define NTL_DEBUGSTREAM_ERR(a)			RWS_DEBUGSTREAM_ERR(a)
##define NTL_TRACE_NO_FUNC(a)			RWS_TRACE_NO_FUNC(a)
##define NTL_RWS_TRACEIF(cond, a)		RWS_RWS_TRACEIF(cond, a)


#////////////////////////////////////////////////////////////////////////
#							NTL assert macro							//
#////////////////////////////////////////////////////////////////////////

NTL_ASSERTFAIL = lambda msg: RWS_ASSERTFAIL(msg)
NTL_ASSERT = lambda condition, msg: RWS_ASSERT(condition, msg)
NTL_ASSERTE = lambda condition: RWS_ASSERTE(condition)

NTL_TABLE_ASSERT_FAIL = lambda msg: RWS_TABLE_ASSERT_FAIL(msg)
NTL_TABLE_ASSERT = lambda condition, msg: RWS_TABLE_ASSERT(condition, msg)
NTL_TABLE_ASSERTE = lambda condition: RWS_TABLE_ASSERTE(condition)

NTL_ARRAY_ASSERT_FAIL = lambda msg: DEBUG_ARRAY_ASSERT_FAIL(msg)
NTL_ARRAY_ASSERT = lambda max, index, msg: DEBUG_ARRAY_ASSERT(max, index, msg)
NTL_ARRAY_ASSERTE = lambda max, index: DEBUG_ARRAY_ASSERTE(max, index)

NTL_ARRAY_MIN_ASSERT_FAIL = lambda msg: DEBUG_ARRAY_MIN_ASSERT_FAIL(msg)
NTL_ARRAY_MIN_ASSERT = lambda min, max, index, msg: DEBUG_ARRAY_MIN_ASSERT(min, max, index, msg)
NTL_ARRAY_MIN_ASSERTE = lambda min, max, index: DEBUG_ARRAY_MIN_ASSERTE(min, max, index)


NTL_REGISTER_DEBUG_OUTPUT_CALLBACK = lambda callback: RWS_RESISTER_DEBUG_CALLBACK(callback)
NTL_UNREGISTER_DEBUG_OUTPUT_CALLBACK = lambda callback: RWS_UNRESISTER_DEBUG_CALLBACK(callback)


#////////////////////////////////////////////////////////////////////////
#							NTL warning macro							//
#////////////////////////////////////////////////////////////////////////

NTL_WARNING_MESSAGE = lambda msg: RWS_WARNING_MESSAGE(msg)
NTL_WARNING = lambda condition, msg: RWS_WARNING(condition, msg)
NTL_WARNINGE = lambda condition: RWS_WARNINGE(condition)

NTL_TABLE_WARNING_MESSAGE = lambda msg: RWS_TABLE_WARNING_MESSAGE(msg)
NTL_TABLE_WARNING = lambda condition, msg: RWS_TABLE_WARNING(condition, msg)
NTL_TABLE_WARNINGE = lambda condition: RWS_TABLE_WARNINGE(condition)


#////////////////////////////////////////////////////////////////////////
#							NTL trace macro								//
#////////////////////////////////////////////////////////////////////////

NTL_TRACE_MESSAGE = lambda msg: DEBUG_TRACE_MESSAGE(msg)
NTL_TRACE = lambda condition, msg: DEBUG_TRACE(condition, msg)
NTL_TRACEE = lambda condition: DEBUG_TRACEE(condition)


NTL_REGISTER_TRACE_OUTPUT_CALLBACK = lambda callback: RWS_RESISTER_TRACE_CALLBACK(callback)
NTL_UNREGISTER_TRACE_OUTPUT_CALLBACK = lambda callback: RWS_UNRESISTER_TRACE_CALLBACK(callback)



NTL_PRE = lambda condition: RWS_PRE(condition)
NTL_POST = lambda condition: RWS_POST(condition)


NTL_FUNCTION = lambda a: RWS_FUNCTION(a)
NTL_RETURN = lambda _rwsreturnval: RWS_RETURN(_rwsreturnval)
NTL_RETURNVOID = lambda : RWS_RETURNVOID()

##define NTL_FUNCTION(a)
##define NTL_RETURN(_rwsreturnval)		return _rwsreturnval
##define NTL_RETURNVOID()				return;


#
# Assert와 trace를 로직을 검토하여 작업을 했는지 여부를
# 판별하기 위해 다음 매크로를 이용하여 주십시요.
# 작업이 완료되면 이름을 일괄적으로 바꾸도록 하겠습니다.

DBO_FAIL = lambda msg: NTL_ASSERTFAIL(msg)
DBO_ASSERT = lambda condition, msg: NTL_ASSERT(condition, msg)
DBO_ASSERTE = lambda condition: NTL_ASSERTE(condition)

DBO_TABLE_ASSERT_FAIL = lambda msg: NTL_TABLE_ASSERT_FAIL(msg)
DBO_TABLE_ASSERT = lambda condition, msg: NTL_TABLE_ASSERT(condition, msg)
DBO_TABLE_ASSERTE = lambda condition: NTL_TABLE_ASSERTE(condition)

DBO_ARRAY_ASSERT_FAIL = lambda msg: NTL_ARRAY_ASSERT_FAIL(msg)
DBO_ARRAY_ASSERT = lambda max, index, msg: NTL_ARRAY_ASSERT(max, index, msg)
DBO_ARRAY_ASSERTE = lambda max, index: NTL_ARRAY_ASSERTE(max, index)

DBO_ARRAY_MIN_ASSERT_FAIL = lambda msg: NTL_ARRAY_MIN_ASSERT_FAIL(msg)
DBO_ARRAY_MIN_ASSERT = lambda min, max, index, msg: NTL_ARRAY_MIN_ASSERT(min, max, index, msg)
DBO_ARRAY_MIN_ASSERTE = lambda min, max, index: NTL_ARRAY_MIN_ASSERTE(min, max, index)


DBO_REGISTER_DEBUG_OUTPUT_CALLBACK = lambda callback: NTL_REGISTER_DEBUG_OUTPUT_CALLBACK(callback)
DBO_UNREGISTER_DEBUG_OUTPUT_CALLBACK = lambda callback: NTL_UNREGISTER_DEBUG_OUTPUT_CALLBACK(callback)


# NTL warning macro
DBO_WARNING_MESSAGE = lambda msg: NTL_WARNING_MESSAGE(msg)
DBO_WARNING = lambda condition, msg: NTL_WARNING(condition, msg)
DBO_WARNINGE = lambda condition: NTL_WARNINGE(condition)

DBO_TABLE_WARNING_MESSAGE = lambda msg: NTL_TABLE_WARNING_MESSAGE(msg)
DBO_TABLE_WARNING = lambda condition, msg: NTL_TABLE_WARNING(condition, msg)
DBO_TABLE_WARNINGE = lambda condition: NTL_TABLE_WARNINGE(condition)


# NTL trace macro
DBO_TRACE_MESSAGE = lambda msg: NTL_TRACE_MESSAGE(msg)
DBO_TRACE = lambda condition, msg: NTL_TRACE(condition, msg)
DBO_TRACEE = lambda condition: NTL_TRACEE(condition)


DBO_REGISTER_TRACE_OUTPUT_CALLBACK = lambda callback: NTL_REGISTER_TRACE_OUTPUT_CALLBACK(callback)
DBO_UNREGISTER_TRACE_OUTPUT_CALLBACK = lambda callback: NTL_UNREGISTER_TRACE_OUTPUT_CALLBACK(callback)

#
#
# \ingroup MemHandler
#
# memory 관련해서 renderware studio의 macro를 wrapping.
# 사용 방법은 memoryhandelr.h/cpp를 참조해 주세요.
# RenderWare Studio에서는 new, delete operator 연산자를 재정의 하고 있으며, memory profiler 기능이 제공된다.
# 내부적으로 malloc 함수를 사용한다.
# 또한 macro NTL_OP_NEW, NTL_NEW, NTL_OP_NEW_TYPE, NTL_NEW_TYPE 은 new 연산자를 사용하고 있으며,
# __FILE__ , __LINE__ , Memory type등의 momery profiler에 부가적인 정보를 추가하도록 되어 있다.
# memory type에는 RWS_MEMORY_TYPE_RW, RWS_MEMORY_TYPE_STD, RWS_MEMORY_TYPE_RWS, RWS_MEMORY_TYPE_USER 등이
# 제공되고 있는데, 디버깅 뿐만아니라 사용하는 함수도 다르다.
# RWS_MEMORY_TYPE_RW => RenderWare allocations 인 RwMalloc, RwCalloc and RwRealloc functions를 사용한다.
# RWS_MEMORY_TYPE_STD => standard memory allocations, via the global operator new 를 사용한다.
# RWS_MEMORY_TYPE_RWS => standard memory allocations, via the global operator new 를 사용하고, 'RWS_NEW' and 'RWS_OP_NEW'
# macro가 사용된다.
# RWS_MEMORY_TYPE_USER => standard memory allocations, via the global operator new 를 사용하고, 'NTL_NEW_TYPE' and 'NTL_OP_NEW_TYPE'
# macro가 사용된다.
#


#
# // RWS_MEMORY_TYPE_RW 인자로 사용된다.
# void *RWSMalloc(size_t size, RwUInt32 hint);
# void RWSFree(void *pMem);
# void *RWSReAlloc(void *pMem, size_t newSize, RwUInt32 hint);
# void *RWSCalloc(size_t num, size_t size, RwUInt32 hint);

#
# \ingroup MemHandler
# ============= 사용방법 =============
# int *pTemp = NTL_NEW int;
# int *pTemp = NTL_NEW int[10];
# ====================================

NTL_NEW = RWS_NEW

# by agebreak
NTL_DELETE = lambda  p : RWS_DELETE( p )
NTL_ARRAY_DELETE = lambda  p : RWS_ARRAY_DELETE( p )

B2b = lambda val: (val ? True : False) ///< BOOL형을 bool형으로 변경한다.


# #endif
