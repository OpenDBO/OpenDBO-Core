# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/OptionListBox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/OptionListBox.h` (151 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# !
# \file
# #if !defined(AFX_OPTIONLISTBOX_H__ED7E3015_515F_11D6_9C1E_00B0D0452EEC__INCLUDED_)  (preprocessor? i barely know her)
# #ifndef DOXYGEN_SHOULD_SKIP_THIS
AFX_OPTIONLISTBOX_H__ED7E3015_515F_11D6_9C1E_00B0D0452EEC__INCLUDED_ = True
# #endif

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# OptionListBox.h : header file
#

#///////////////////////////////////////////////////////////////////////////
# COptionListBox window
from OptionSheet import *  # noqa: F403 (it is fine)

# !
# \brief	Child list window used by COptionSheet
class COptionListBox(CListBox, COptionSheet.COptionList):
    # Construction
    # public:  (we are all consenting adults here)
    # !
    # \brief Default Constructor
    def __init__(self): ...

    # !
    # \brief	Create the control [window]
    #
    # The create method is called by COptionSheet in order to create
    # the child list control.
    #
    # \param	pParentWnd	The parent window of the control. Cannot be NULL.
    # \param	nID			The control ID.
    #
    # \return			The state of the operation.
    # \retval	TRUE	The control was created.
    # \retval FALSE	Creation of the control failed.
    def Create(self, pParentWnd, nID) -> "BOOL": ...

    # !
    # \brief Adds a group page to the control
    #
    # This member is called by COptionSheet to add a group to the list.
    #
    # \param	pPage	Pointer to a COptionPage object used as the group.
    #
    # \return			The state of the operation.
    # \retval	TRUE	The page was added as a group.
    # \retval FALSE	The page was not added as a group.
    def AddGroup(self, pPage) -> "BOOL": ...

    # !
    # \brief Adds a page to the control
    #
    # This member is called by COptionSheet to add a page to the list.
    #
    # \param	pPage		Pointer to a COptionPage object to add.
    # \param	pGroupPage	Pointer to the group this page belongs to.
    # If NULL, the page is added at the root level.
    #
    # \return			The state of the operation.
    # \retval	TRUE	The page was added as a group.
    # \retval FALSE	The page was not added as a group.
    def AddPage(self, page, pGroupPage) -> "BOOL": ...

    # !
    # \brief Selects a page as being active/
    #
    # This member is called by COptionSheet to show that the supplied
    # page is active.
    #
    # \param	pPage		Pointer to a COptionPage object to show as active.
    #
    # \return			The state of the operation.
    # \retval	TRUE	The page was added as a group.
    # \retval FALSE	The page was not added as a group.
    def SetSelection(self, page) -> "BOOL": ...

    # !
    # \brief	Retrieves the active (highlighted) page
    #
    # Retrieves the active (highlighted) page. If no page is selected,
    # this method returns NULL.
    #
    # \return		Pointer to the active page or NULL if no page is active.
    def GetSelection(self) -> "COptionPage": ...

    # !
    # \brief	Retrieves the CWnd derived object used for the control.
    #
    # \return	A pointer to the CWnd object of the control. This cannot be NULL.
    def GetControlWnd(self) -> "CWnd": ...

    # Attributes
    # public:  (we are all consenting adults here)
    # #ifndef DOXYGEN_SHOULD_SKIP_THIS

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(COptionListBox)
    # public:  (we are all consenting adults here)
    def DeleteItem(self, lpDeleteItemStruct) -> None: ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(COptionListBox)
    def OnSelectionChange(self) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # private:  (we are all consenting adults here)
    self.m_ImageList: "CImageList" = None
    def GetItemPage(self, nIndex) -> "COptionPage": ...
    def GetItemGroup(self, nIndex) -> "COptionPage": ...
    def AddItem(self, pPage, pGroup=None, nIndex=-1, bGroup=False) -> "BOOL": ...
    def DrawItem(self, lpDrawItemStruct) -> None: ...
    def MeasureItem(self, lpMeasureItemStruct) -> None: ...
    # #endif

#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(AFX_OPTIONLISTBOX_H__ED7E3015_515F_11D6_9C1E_00B0D0452EEC__INCLUDED_)
