# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/BTAtlWindow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/BTAtlWindow.h` (360 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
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
# Description: This class provides better error handling for ATL/WTL windows.
# Author: Maksim Pyatkovskiy.
#
# This source code is only intended as a supplement to the
# BugTrap package reference and related electronic documentation
# provided with the product. See these sources for detailed
# information regarding the BugTrap package.

# #ifndef _BTATLWINDOW_H_  (preprocessor? i barely know her)
_BTATLWINDOW_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef _BUGTRAP_H_
# #error Include BugTrap.h first
# #endif // _BUGTRAP_H_

# #ifndef __cplusplus
# #error C++ compiler is required
# #endif // __cplusplus

# #ifndef __ATLWIN_H__
# #error This class cannot be used in non ATL applications
# #endif // __ATLWIN_H__

class ATL:  # namespace (namespaces are just classes if you squint)

    # #if ! defined _ATL_NO_EXCEPTIONS || defined _EXCEPTION_
    _BTWND_INITIALIZER_ = : m_pfnFilter(BT_SehFilter), m_pfnBaseWndProc(BASE_CLASS.GetWindowProc()), BASE_CLASS
    # #else
    _BTWND_INITIALIZER_ = : m_pfnBaseWndProc(BASE_CLASS.GetWindowProc()), BASE_CLASS
    # #endif // _ATL_NO_EXCEPTIONS && ! _EXCEPTION_

    #/ This class adds error handling to ATL/WTL windows.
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
        def WindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT CALLBACK": ...
        #/ Overridden to return address of custom window procedure.
        def GetWindowProc(self) -> "WNDPROC": ...

        # private:  (we are all consenting adults here)
        # #if ! defined _ATL_NO_EXCEPTIONS || defined _EXCEPTION_
        #/ This window procedure intercepts C++ exceptions.
        def CppExceptionHandler(self, hWnd, uMsg, wParam, lParam) -> "LRESULT": ...
        #/ Exception filter.
        def LONG(self, pExceptionPointers): ...
        # #ifdef _M_X64
        #/ This window procedure saves exception context.
        def SaveExceptionContext(self, hWnd, uMsg, wParam, lParam) -> "LRESULT": ...
        #/ Exception context.
        self.m_ExceptionPointers: "EXCEPTION_POINTERS" = None
        # #endif // _M_X64
        # #endif // _ATL_NO_EXCEPTIONS && ! _EXCEPTION_
        #/ Cached address of base window procedure.
        self.m_pfnBaseWndProc: "WNDPROC" = None

    # #undef _BTWND_INITIALIZER_

    #
    # @return address of window procedure.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    inline WNDPROC BTWindow<BASE_CLASS>.GetWindowProc()
        return &WindowProc

    # #if ! defined _ATL_NO_EXCEPTIONS || defined _EXCEPTION_
    # #ifdef _M_X64
    #
    # @param hWnd - window handle.
    # @param uMsg - specifies the Windows message to be processed.
    # @param wParam - provides additional information used in message processing.
    # @param lParam - provides additional information used in message processing.
    # @return the return value depends on the message.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    # LRESULT BTWindow<BASE_CLASS>::SaveExceptionContext(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)  (no idea what this block is)
    if True:
        # __try  (no idea what this block is)
        if True:
            return (*m_pfnBaseWndProc)(hWnd, uMsg, wParam, lParam)
        # __except (CopyMemory(&m_ExceptionPointers, GetExceptionInformation(), sizeof(m_ExceptionPointers)), EXCEPTION_CONTINUE_SEARCH)  (no idea what this block is)
        if True:
            return 0
    # #endif // _M_X64

    #
    # @param hWnd - window handle.
    # @param uMsg - specifies the Windows message to be processed.
    # @param wParam - provides additional information used in message processing.
    # @param lParam - provides additional information used in message processing.
    # @return the return value depends on the message.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    # LRESULT BTWindow<BASE_CLASS>::CppExceptionHandler(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)  (no idea what this block is)
    if True:
        try:
            # #ifdef _M_X64
            return SaveExceptionContext(hWnd, uMsg, wParam, lParam)
            # #else
            return (*m_pfnBaseWndProc)(hWnd, uMsg, wParam, lParam)
            # #endif// ! _M_X64
        # #ifndef _ATL_NO_EXCEPTIONS
        except Exception:  # was catch(CAtlException& rException)
            BT_SetUserMessageFromCode(rException.m_hr)
            # an exception will be caught by SEH handler
            raise Exception("something")
        # #endif // _ATL_NO_EXCEPTIONS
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
    # #endif // ! _ATL_NO_EXCEPTIONS || _EXCEPTION_

    #
    # @param hWnd - window handle.
    # @param uMsg - specifies the Windows message to be processed.
    # @param wParam - provides additional information used in message processing.
    # @param lParam - provides additional information used in message processing.
    # @return the return value depends on the message.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    # LRESULT BTWindow<BASE_CLASS>::WindowProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)  (no idea what this block is)
    if True:
        # This cast requires direct inheritance from CWindowImplBase, i.e.
        # CWindowImplBase descendant should be declared first in the list of base classes.
        # More generic solution would require additional template arguments.
        pThis = hWnd
        # #if ! defined _ATL_NO_EXCEPTIONS || defined _EXCEPTION_
        # __try  (no idea what this block is)
        if True:
            return pThis.CppExceptionHandler(hWnd, uMsg, wParam, lParam)
        # __except ((*pThis->m_pfnFilter)(GetExceptionInformation()))  (no idea what this block is)
        if True:
            pThis.m_pfnFilter = BT_SehFilter
            return 0
        # #else
        # __try  (no idea what this block is)
        if True:
            return (*pThis.m_pfnBaseWndProc)(hWnd, uMsg, wParam, lParam)
        # __except (BT_SehFilter(GetExceptionInformation()))  (no idea what this block is)
        if True:
            return 0
        # #endif // _ATL_NO_EXCEPTIONS && ! _EXCEPTION_

    # #if ! defined _ATL_NO_EXCEPTIONS || defined _EXCEPTION_
    _BTDLG_INITIALIZER_ = : m_pfnFilter(BT_SehFilter), m_pfnBaseDlgProc(BASE_CLASS.GetDialogProc()), BASE_CLASS
    # #else
    _BTDLG_INITIALIZER_ = : m_pfnBaseDlgProc(BASE_CLASS.GetDialogProc()), BASE_CLASS
    # #endif // _ATL_NO_EXCEPTIONS && ! _EXCEPTION_

    #/ This class adds error handling to ATL/WTL dialogs.
    #/ Only one form of exception handling is permitted per function,
    #/ therefore this class uses two functions to catch C++ and Windows errors.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    class BTDialog(BASE_CLASS):
        # protected:  (we are all consenting adults here)
        #/ Object initialization (0 parameters).
        def __init__(self, _BTDLG_INITIALIZER_):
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
        #/ This dialog procedure uses SEH to intercept all unhandled exceptions.
        def DialogProc(self, hWnd, uMsg, wParam, lParam) -> "INT_PTR CALLBACK": ...
        #/ Overridden to return address of custom dialog procedure.
        def GetDialogProc(self) -> "DLGPROC": ...

        # private:  (we are all consenting adults here)
        # #if ! defined _ATL_NO_EXCEPTIONS || defined _EXCEPTION_
        #/ This dialog procedure intercepts C++ exceptions.
        def CppExceptionHandler(self, hWnd, uMsg, wParam, lParam) -> "INT_PTR": ...
        #/ Exception filter.
        def LONG(self, pExceptionPointers): ...
        # #ifdef _M_X64
        #/ This window procedure saves exception context.
        def SaveExceptionContext(self, hWnd, uMsg, wParam, lParam) -> "INT_PTR": ...
        #/ Exception context.
        self.m_ExceptionPointers: "EXCEPTION_POINTERS" = None
        # #endif // _M_X64
        # #endif // _ATL_NO_EXCEPTIONS && ! _EXCEPTION_
        #/ Cached address of base dialog procedure.
        self.m_pfnBaseDlgProc: "DLGPROC" = None

    # #undef _BTDLG_INITIALIZER_

    #
    # @return address of dialog procedure.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    inline DLGPROC BTDialog<BASE_CLASS>.GetDialogProc()
        return &DialogProc

    # #if ! defined _ATL_NO_EXCEPTIONS || defined _EXCEPTION_
    # #ifdef _M_X64
    #
    # @param hWnd - window handle.
    # @param uMsg - specifies the Windows message to be processed.
    # @param wParam - provides additional information used in message processing.
    # @param lParam - provides additional information used in message processing.
    # @return the return value depends on the message.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    # INT_PTR BTDialog<BASE_CLASS>::SaveExceptionContext(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)  (no idea what this block is)
    if True:
        # __try  (no idea what this block is)
        if True:
            return (*m_pfnBaseDlgProc)(hWnd, uMsg, wParam, lParam)
        # __except (CopyMemory(&m_ExceptionPointers, GetExceptionInformation(), sizeof(m_ExceptionPointers)), EXCEPTION_CONTINUE_SEARCH)  (no idea what this block is)
        if True:
            return 0
    # #endif // _M_X64

    #
    # @param hWnd - window handle.
    # @param uMsg - specifies the Windows message to be processed.
    # @param wParam - provides additional information used in message processing.
    # @param lParam - provides additional information used in message processing.
    # @return the return value depends on the message.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    # INT_PTR BTDialog<BASE_CLASS>::CppExceptionHandler(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)  (no idea what this block is)
    if True:
        try:
            # #ifdef _M_X64
            return SaveExceptionContext(hWnd, uMsg, wParam, lParam)
            # #else
            return (*m_pfnBaseDlgProc)(hWnd, uMsg, wParam, lParam)
            # #endif// ! _M_X64
        # #ifndef _ATL_NO_EXCEPTIONS
        except Exception:  # was catch(CAtlException& rException)
            BT_SetUserMessageFromCode(rException.m_hr)
            # an exception will be caught by SEH handler
            raise Exception("something")
        # #endif // _ATL_NO_EXCEPTIONS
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
    # #endif // ! _ATL_NO_EXCEPTIONS || _EXCEPTION_

    #
    # @param hWnd - window handle.
    # @param uMsg - specifies the Windows message to be processed.
    # @param wParam - provides additional information used in message processing.
    # @param lParam - provides additional information used in message processing.
    # @return the return value depends on the message.
    # template <class BASE_CLASS>  (duck typing has entered the chat)
    # INT_PTR BTDialog<BASE_CLASS>::DialogProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)  (no idea what this block is)
    if True:
        # This cast requires direct inheritance from CDialogImplBase, i.e.
        # CDialogImplBase descendant should be declared first in the list of base classes.
        # More generic solution would require additional template arguments.
        pThis = hWnd
        # #if ! defined _ATL_NO_EXCEPTIONS || defined _EXCEPTION_
        # __try  (no idea what this block is)
        if True:
            return pThis.CppExceptionHandler(hWnd, uMsg, wParam, lParam)
        # __except ((*pThis->m_pfnFilter)(GetExceptionInformation()))  (no idea what this block is)
        if True:
            pThis.m_pfnFilter = BT_SehFilter
            return 0
        # #else
        # __try  (no idea what this block is)
        if True:
            return (*pThis.m_pfnBaseDlgProc)(hWnd, uMsg, wParam, lParam)
        # __except (BT_SehFilter(GetExceptionInformation()))  (no idea what this block is)
        if True:
            return 0
        # #endif // _ATL_NO_EXCEPTIONS && ! _EXCEPTION_


# #ifndef BT_DO_NOT_USE_DEFAULT_NAMESPACES
from ATL import *
# #endif // BT_DO_NOT_USE_DEFAULT_NAMESPACES

# #endif // _BTATLWINDOW_H_
