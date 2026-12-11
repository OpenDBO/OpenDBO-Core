# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/BTMfcWindow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/BTMfcWindow.h` (172 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# This is a part of the BugTrap package.
# Copyright (c) 2005-2009 IntelleSoft.
# All rights reserved.
#
# Description: This class provides better error handling for MFC windows.
# Author: Maksim Pyatkovskiy.
#
# This source code is only intended as a supplement to the
# BugTrap package reference and related electronic documentation
# provided with the product. See these sources for detailed
# information regarding the BugTrap package.

# #ifndef _BTMFCWINDOW_H_  (preprocessor? i barely know her)
_BTMFCWINDOW_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef _BUGTRAP_H_
# #error Include BugTrap.h first
# #endif // _BUGTRAP_H_

# #ifndef __cplusplus
# #error C++ compiler is required
# #endif // __cplusplus

# #ifndef __AFX_H__
# #error This class cannot be used in non MFC applications
# #endif // __AFX_H__

class MFC:  # namespace (namespaces are just classes if you squint)

    _BTWND_INITIALIZER_ = : m_pfnFilter(BT_SehFilter), BASE_CLASS

    #/ This class substitutes default MFC error handling.
    #/ Only one form of exception handling is permitted per function,
    #/ therefore this class uses two functions to catch C++ and Windows errors.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    class BTWindow(BASE_CLASS):
        # protected:  (we are all consenting adults here)
        #/ Object initialization (0 parameters).
        def __init__(self, _BTWND_INITIALIZER_):
            pass
        #/ Object initialization (1 parameter).
        # template <typename T1>  (duck typing has entered the chat)
        def __init__(self, param1):
            pass
        #/ Object initialization (2 parameters)
        # template <typename T1, typename T2>  (duck typing has entered the chat)
        def __init__(self, param1, param1, param2):
            pass
        #/ Object initialization (3 parameters).
        # template <typename T1, typename T2, typename T3>  (duck typing has entered the chat)
        def __init__(self, param1, param2, param1, param2, param3):
            pass
        #/ Object initialization (4 parameters).
        # template <typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
        def __init__(self, param1, param2, param3, param1, param2, param3, param4):
            pass
        #/ Object initialization (5 parameters).
        # template <typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
        def __init__(self, param1, param2, param3, param4, param1, param2, param3, param4, param5):
            pass
        #/ This window procedure uses SEH to intercept all unhandled exceptions.
        def WindowProc(self, uMsg, wParam, lParam) -> "LRESULT": ...

        # private:  (we are all consenting adults here)
        #/ This window procedure intercepts MFC exceptions.
        def CppExceptionHandler(self, uMsg, wParam, lParam) -> "LRESULT": ...
        #/ Exception filter.
        def LONG(self, pExceptionPointers): ...
        # #ifdef _M_X64
        #/ This window procedure saves exception context.
        def SaveExceptionContext(self, uMsg, wParam, lParam) -> "LRESULT": ...
        #/ Exception context.
        self.m_ExceptionPointers: "EXCEPTION_POINTERS" = None
        # #endif // _M_X64

    # #undef _BTWND_INITIALIZER_

    # #ifdef _M_X64
    #
    # @param uMsg - specifies the Windows message to be processed.
    # @param wParam - provides additional information used in message processing.
    # @param lParam - provides additional information used in message processing.
    # @return the return value depends on the message.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    # LRESULT BTWindow<BASE_CLASS>::SaveExceptionContext(UINT uMsg, WPARAM wParam, LPARAM lParam)  (no idea what this block is)
    if True:
        # __try  (no idea what this block is)
        if True:
            return BASE_CLASS.WindowProc(uMsg, wParam, lParam)
        # __except (CopyMemory(&m_ExceptionPointers, GetExceptionInformation(), sizeof(m_ExceptionPointers)), EXCEPTION_CONTINUE_SEARCH)  (no idea what this block is)
        if True:
            return 0
    # #endif // _M_X64

    #
    # @param uMsg - specifies the Windows message to be processed.
    # @param wParam - provides additional information used in message processing.
    # @param lParam - provides additional information used in message processing.
    # @return the return value depends on the message.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    # LRESULT BTWindow<BASE_CLASS>::CppExceptionHandler(UINT uMsg, WPARAM wParam, LPARAM lParam)  (no idea what this block is)
    if True:
        try:
            # #ifdef _M_X64
            return SaveExceptionContext(uMsg, wParam, lParam)
            # #else
            return BASE_CLASS.WindowProc(uMsg, wParam, lParam)
            # #endif// ! _M_X64
        except Exception:  # was catch(CException* pException)
            ASSERT(pException.IsKindOf(RUNTIME_CLASS(CException)))
            # extract error message
            szErrorMessage = [None] * 512  # was TCHAR[512]
            if pException.GetErrorMessage(szErrorMessage, len(szErrorMessage) / len(TCHAR)):
                BT_SetUserMessage(szErrorMessage)
            pException.Delete()
            m_pfnFilter = BT_CppFilter
            # an exception will be caught by SEH handler
            raise Exception("something")
        # #ifdef _EXCEPTION_
        except Exception:  # was catch(std::exception& rException)
            # extract error message
            pszErrorMessageA = rException.what()
            if pszErrorMessageA != None and *pszErrorMessageA != '\0':
                # #ifdef _UNICODE
                dwErrorMessageSizeW = MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, None, 0)
                # alloca() cannot be used in catch block
                pszErrorMessageW = malloc(dwErrorMessageSizeW * len(WCHAR))
                if pszErrorMessageW != None:
                    MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, pszErrorMessageW, dwErrorMessageSizeW)
                    BT_SetUserMessage(pszErrorMessageW)
                    free(pszErrorMessageW)
                # #else
                BT_SetUserMessage(pszErrorMessageA)
                # #endif // ! _UNICODE
            m_pfnFilter = BT_CppFilter
            # an exception will be caught by SEH handler
            raise Exception("something")
        # #endif // _EXCEPTION_

    #
    # @param uMsg - specifies the Windows message to be processed.
    # @param wParam - provides additional information used in message processing.
    # @param lParam - provides additional information used in message processing.
    # @return the return value depends on the message.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    # LRESULT BTWindow<BASE_CLASS>::WindowProc(UINT uMsg, WPARAM wParam, LPARAM lParam)  (no idea what this block is)
    if True:
        # __try  (no idea what this block is)
        if True:
            return CppExceptionHandler(uMsg, wParam, lParam)
            # #ifdef _M_X64
        # __except ((*m_pfnFilter)(&m_ExceptionPointers))  (no idea what this block is)
        if True:
            pass  # TODO(snake): port the rest of this
            # #else
        # __except ((*m_pfnFilter)(GetExceptionInformation()))  (no idea what this block is)
        if True:
            # #endif// ! _M_X64
            m_pfnFilter = BT_SehFilter
            return 0


# #ifndef BT_DO_NOT_USE_DEFAULT_NAMESPACES
from MFC import *
# #endif // BT_DO_NOT_USE_DEFAULT_NAMESPACES

# #endif // _BTMFCWINDOW_H_
