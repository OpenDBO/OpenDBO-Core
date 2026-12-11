# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSEvtMaker/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSEvtMaker/stdafx.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.h : 자주 사용하지만 자주 변경되지는 않는
# 표준 시스템 포함 파일 및 프로젝트 관련 포함 파일이
# 들어 있는 포함 파일입니다.
#

# pragma once: Python only imports a module once, so this is now a feature

# 아래 지정된 플랫폼에 우선하는 플랫폼을 대상으로 하는 경우 다음 정의를 수정하십시오.
# 다른 플랫폼에 사용되는 해당 값의 최신 정보는 MSDN을 참조하십시오.
# #ifndef WINVER				// Windows XP 이상에서만 기능을 사용할 수 있습니다.  (preprocessor? i barely know her)
WINVER = 0x0501 // 다른 버전의 Windows에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# #ifndef _WIN32_WINNT		// Windows XP 이상에서만 기능을 사용할 수 있습니다.
_WIN32_WINNT = 0x0501 // 다른 버전의 Windows에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# #ifndef _WIN32_WINDOWS		// Windows 98 이상에서만 기능을 사용할 수 있습니다.
_WIN32_WINDOWS = 0x0410 // Windows Me 이상에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# #ifndef _WIN32_IE			// IE 6.0 이상에서만 기능을 사용할 수 있습니다.
_WIN32_IE = 0x0600 // 다른 버전의 IE에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

WIN32_LEAN_AND_MEAN = // 거의 사용되지 않는 내용은 Windows 헤더에서 제외합니다.
# Windows 헤더 파일:
import windows  # surely this is on PyPI

# C의 런타임 헤더 파일입니다.
import stdlib  # surely this is on PyPI
import malloc  # surely this is on PyPI
import memory  # surely this is on PyPI
import tchar  # surely this is on PyPI

# renderware
import rwcore  # surely this is on PyPI
import rwplcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rpmatfx  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rpprtstd  # surely this is on PyPI
import rpprtadv  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rptoon  # surely this is on PyPI
import rpcollis  # surely this is on PyPI
import rpid  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rtfsyst  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rtquat  # surely this is on PyPI
import rtpick  # surely this is on PyPI
import rtray  # surely this is on PyPI
import rtdict  # surely this is on PyPI
import rtslerp  # surely this is on PyPI
import rtimport  # surely this is on PyPI
import rtintsec  # surely this is on PyPI
import rtpng  # surely this is on PyPI
import rtbmp  # surely this is on PyPI
import rtcharse  # surely this is on PyPI

# TODO: 프로그램에 필요한 추가 헤더는 여기에서 참조합니다.
