# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/stdafx.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.h : 자주 사용하지만 자주 변경되지는 않는
# 표준 시스템 포함 파일 및 프로젝트 관련 포함 파일이
# 들어 있는 포함 파일입니다.

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef _SECURE_ATL  (preprocessor? i barely know her)
_SECURE_ATL = 1
# #endif

# #ifndef VC_EXTRALEAN
VC_EXTRALEAN = // 거의 사용되지 않는 내용은 Windows 헤더에서 제외합니다.
# #endif

# 아래 지정된 플랫폼에 우선하는 플랫폼을 대상으로 하는 경우 다음 정의를 수정하십시오.
# 다른 플랫폼에 사용되는 해당 값의 최신 정보는 MSDN을 참조하십시오.
# #ifndef WINVER				// Windows XP 이상에서만 기능을 사용할 수 있습니다.
WINVER = 0x0501 // 다른 버전의 Windows에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# #ifndef _WIN32_WINNT		// Windows XP 이상에서만 기능을 사용할 수 있습니다.
_WIN32_WINNT = 0x0501 // 다른 버전의 Windows에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# #ifndef _WIN32_WINDOWS		// Windows 98 이상에서만 기능을 사용할 수 있습니다.
_WIN32_WINDOWS = 0x0501 // Windows Me 이상에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# #ifndef _WIN32_IE			// IE 6.0 이상에서만 기능을 사용할 수 있습니다.
_WIN32_IE = 0x0501 // 다른 버전의 IE에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

_ATL_CSTRING_EXPLICIT_CONSTRUCTORS = // 일부 CString 생성자는 명시적으로 선언됩니다.

# MFC의 공통 부분과 무시 가능한 경고 메시지에 대한 숨기기를 해제합니다.
_AFX_ALL_WARNINGS = True

import afxwin.h_________.._mfc_핵심_및_표준_구성_요소입니다.  # surely this is on PyPI
import afxext.h_________.._mfc_확장입니다.  # surely this is on PyPI


import afxdisp.h________.._mfc_자동화_클래스입니다.  # surely this is on PyPI



# #ifndef _AFX_NO_OLE_SUPPORT
import afxdtctl.h__.._internet_explorer_4_공용_컨트롤에_대한_mfc_지원입니다.  # surely this is on PyPI
# #endif
# #ifndef _AFX_NO_AFXCMN_SUPPORT
import afxcmn.h___.._windows_공용_컨트롤에_대한_mfc_지원입니다.  # surely this is on PyPI
# #endif // _AFX_NO_AFXCMN_SUPPORT
import afxdlgs  # surely this is on PyPI
import afx  # surely this is on PyPI
import afxole  # surely this is on PyPI


import string  # surely this is on PyPI
import map  # surely this is on PyPI
from DboTSCore import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)


from sizecbar import *  # noqa: F403 (it is fine)
from scbarg import *  # noqa: F403 (it is fine)
from scbarcf import *  # noqa: F403 (it is fine)
import afxcview  # surely this is on PyPI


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


# #ifdef _UNICODE
# #if defined _M_IX86
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='x86' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #elif defined _M_IA64
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='ia64' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #elif defined _M_X64
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='amd64' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #else
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='*' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #endif
# #endif
