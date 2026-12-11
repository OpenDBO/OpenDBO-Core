# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/stdafx.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.h : 잘 변경되지 않고 자주 사용하는
# 표준 시스템 포함 파일 및 프로젝트 관련 포함 파일이
# 들어 있는 포함 파일입니다.

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef VC_EXTRALEAN  (preprocessor? i barely know her)
VC_EXTRALEAN = // Windows 헤더에서 거의 사용되지 않는 내용을 제외시킵니다.
# #endif

# 아래 지정된 플랫폼보다 우선하는 플랫폼을 대상으로 하는 경우 다음 정의를 수정하십시오.
# 다른 플랫폼에 사용되는 해당 값의 최신 정보는 MSDN을 참조하십시오.
# #ifndef WINVER				// Windows 95 및 Windows NT 4 이후 버전에서만 기능을 사용할 수 있습니다.
WINVER = 0x0501 // Windows 98과 Windows 2000 이후 버전에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# #ifndef _WIN32_WINNT		// Windows NT 4 이후 버전에서만 기능을 사용할 수 있습니다.
_WIN32_WINNT = 0x0501 // Windows 98과 Windows 2000 이후 버전에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# #ifndef _WIN32_WINDOWS		// Windows 98 이후 버전에서만 기능을 사용할 수 있습니다.
_WIN32_WINDOWS = 0x0410 // Windows Me 이후 버전에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# #ifndef _WIN32_IE			// IE 4.0 이후 버전에서만 기능을 사용할 수 있습니다.
_WIN32_IE = 0x0600 // IE 5.0 이후 버전에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

_ATL_CSTRING_EXPLICIT_CONSTRUCTORS = // 일부 CString 생성자는 명시적으로 선언됩니다.

# MFC의 공통 부분과 무시 가능한 경고 메시지에 대한 숨기기를 해제합니다.
_AFX_ALL_WARNINGS = True


import afxwin.h_________.._mfc_핵심_및_표준_구성_요소  # surely this is on PyPI
import afxext.h_________.._mfc_익스텐션  # surely this is on PyPI
import afxdisp.h________.._mfc_자동화_클래스  # surely this is on PyPI


import afxdtctl.h__.._internet_explorer_4_공용_컨트롤에_대한_mfc_지원  # surely this is on PyPI
# #ifndef _AFX_NO_AFXCMN_SUPPORT
import afxcmn.h___.._windows_공용_컨트롤에_대한_mfc_지원  # surely this is on PyPI
# #endif // _AFX_NO_AFXCMN_SUPPORT

from precomp_ntlplatform import *  # noqa: F403 (it is fine)
from NtlSharedCommon import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)

dGETAFX = lambda : ((AfxGetApp()))
dGETFRM = lambda : ((((AfxGetApp())).m_pFrm))
dGETDOC = lambda : ((((AfxGetApp())).m_pDoc))
dGETAPP = lambda : (((AfxGetApp())).m_NtlWEApplication)
dGETMGR = lambda : ((((AfxGetApp())).m_NtlWEApplication.GetInstance()).GetNtlPLWorldEntity().GetWorldFieldMgr())
dGETHDL = lambda : ((((AfxGetApp())).m_NtlWEApplication.GetInstance()).m_pEventHandler)
