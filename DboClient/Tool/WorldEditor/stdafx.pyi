# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/stdafx.h` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.h : 잘 변경되지 않고 자주 사용하는
# 표준 시스템 포함 파일 및 프로젝트 관련 포함 파일이
# 들어 있는 포함 파일입니다.
# #ifndef	_STD_AFX_H_  (preprocessor? i barely know her)
_STD_AFX_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

# #pragma warning (disable:4786)	// template parameter length waning
# #pragma warning (disable:4018)	// sign/unsign Waning
# #pragma warning (disable:4244)	// data converting warning
# #pragma warning (disable:4805)	// bool/BOOL converting warning
# #pragma warning (disable:4311)	// convert warning
# #pragma warning (disable:4312)	// convert warning
# #pragma warning (disable:4275)	// dll parent class warning
# #pragma warning (disable:4100)	// unreferenced formal parameter warning

# #ifndef VC_EXTRALEAN
VC_EXTRALEAN = // Windows 헤더에서 거의 사용되지 않는 내용을 제외시킵니다.
# #endif

# 아래 지정된 플랫폼보다 우선하는 플랫폼을 대상으로 하는 경우 다음 정의를 수정하십시오.
# 다른 플랫폼에 사용되는 해당 값의 최신 정보는 MSDN을 참조하십시오.
# #ifndef WINVER				// Windows 95 및 Windows NT 4 이후 버전에서만 기능을 사용할 수 있습니다.
WINVER = 0x0501
# #endif

# #ifndef _WIN32_WINNT		// Windows NT 4 이후 버전에서만 기능을 사용할 수 있습니다.
_WIN32_WINNT = 0x0501
# #endif

# #ifndef _WIN32_WINDOWS		// Windows 98 이후 버전에서만 기능을 사용할 수 있습니다.
_WIN32_WINDOWS = 0x0501
# #endif

# #ifndef _WIN32_IE			// IE 4.0 이후 버전에서만 기능을 사용할 수 있습니다.
_WIN32_IE = 0x0501
# #endif

_ATL_CSTRING_EXPLICIT_CONSTRUCTORS = // 일부 CString 생성자는 명시적으로 선언됩니다.
_CRT_SECURE_NO_WARNINGS = True
_CRT_NONSTDC_NO_WARNINGS = True

# MFC의 공통 부분과 무시 가능한 경고 메시지에 대한 숨기기를 해제합니다.
_AFX_ALL_WARNINGS = True

import afxwin.h_________.._mfc_핵심_및_표준_구성_요소  # surely this is on PyPI
import afxext.h_________.._mfc_익스텐션  # surely this is on PyPI
import afxdisp.h________.._mfc_자동화_클래스  # surely this is on PyPI

import afxdtctl.h__.._internet_explorer_4_공용_컨트롤에_대한_mfc_지원  # surely this is on PyPI
# #ifndef _AFX_NO_AFXCMN_SUPPORT
import afxcmn.h___.._windows_공용_컨트롤에_대한_mfc_지원  # surely this is on PyPI
# #endif // _AFX_NO_AFXCMN_SUPPORT

import afxtempl  # surely this is on PyPI

# STL

import list  # surely this is on PyPI
import vector  # surely this is on PyPI
# #ifndef _SILENCE_STDEXT_HASH_DEPRECATION_WARNINGS
_SILENCE_STDEXT_HASH_DEPRECATION_WARNINGS = True
# #endif
import hash_map  # surely this is on PyPI
using list
using list
using stdext.hash_map

# Windows API

import winsock2  # surely this is on PyPI
import windowsx  # surely this is on PyPI
import winnls  # surely this is on PyPI

CRTDBG_MAP_ALLOC = True

import stddef  # surely this is on PyPI

# Direct X

import d3d9  # surely this is on PyPI

# Randerware

##include <RwPlCore.h>
import rwcore  # surely this is on PyPI

import rpworld  # surely this is on PyPI
import rpcollis  # surely this is on PyPI
import rpmatfx  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI
import rprandom  # surely this is on PyPI
import rpltmap  # surely this is on PyPI
import rppvs  # surely this is on PyPI

import rtimport  # surely this is on PyPI
import rtintsec  # surely this is on PyPI
import rtpick  # surely this is on PyPI
import rtcharse  # surely this is on PyPI
import rtfsyst  # surely this is on PyPI
import rtdict  # surely this is on PyPI
import rtquat  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rtltmap  # surely this is on PyPI

# NTL Common Library

from NtlSharedCommon import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)

# NTL Core Layer

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)

# NTL Presentation Layer

from NtlPLResource import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLProperty import *  # noqa: F403 (it is fine)
from NtlPLObjectProperty import *  # noqa: F403 (it is fine)
from LegacyEngineCompat import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)

# NTL Framework Layer

from NtlApplication import *  # noqa: F403 (it is fine)
from NtlCamera import *  # noqa: F403 (it is fine)

# Etcs

##include "DebugEx.h"
from PropTree import *  # noqa: F403 (it is fine)
from WorldMonitor import *  # noqa: F403 (it is fine)
from CLogMessageManager import *  # noqa: F403 (it is fine)
from UserDefinedAssert import *  # noqa: F403 (it is fine)

# #endif //_STD_AFX_H_
