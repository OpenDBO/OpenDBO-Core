# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/BGMPropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/BGMPropDlg.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
# #include "afxwin.h"
#
#
# // CBGMPropDlg dialog
#
# class CBGMPropDlg : public CDialog
# {
# 	DECLARE_DYNAMIC(CBGMPropDlg)
#
# public:
# 	CBGMPropDlg(CWnd* pParent = NULL);   // standard constructor
# 	virtual ~CBGMPropDlg();
#
# // Dialog Data
# 	enum { IDD = IDD_ATTR_BGM };
#
# protected:
# 	virtual void DoDataExchange(CDataExchange* pDX);    // DDX/DDV support
#
# 	DECLARE_MESSAGE_MAP()
# public:
# 	afx_msg void OnBnClickedOk();
# public:
# 	afx_msg void OnBnClickedCancel();
# public:
# 	CListBox m_ListBoxBGM;
# public:
# 	virtual BOOL PreTranslateMessage(MSG* pMsg);
# public:
# 	virtual BOOL OnInitDialog();
# public:
# 	afx_msg void OnDestroy();
# public:
# 	afx_msg void OnLbnSelchangeBgmListbox();
# public:
# 	afx_msg void OnBnClickedClear();
# public:
# 	CListBox m_ListBoxEnv;
# public:
# 	afx_msg void OnLbnSelchangeEnvListbox();
# };
