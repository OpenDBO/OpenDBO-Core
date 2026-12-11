# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CInstancePropertyDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CInstancePropertyDialog.cpp` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CInstancePropertyDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from CEntity import *  # noqa: F403 (it is fine)
from WorldEditor import *  # noqa: F403 (it is fine)
from CEntityPropertyTree import *  # noqa: F403 (it is fine)
from CAtomicEntityPropertyTree import *  # noqa: F403 (it is fine)
from CClumpEntityPropertyTree import *  # noqa: F403 (it is fine)
from CLightEntityPropertyTree import *  # noqa: F403 (it is fine)
from CCameraEntityPropertyTree import *  # noqa: F403 (it is fine)
from CAnimationEntityPropertyTree import *  # noqa: F403 (it is fine)

from CInstancePropertyDialog import *  # noqa: F403 (it is fine)


# CInstancePropertyDialog 대화 상자입니다.

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CDlgDlg)
    def ON_WM_SIZE():
        def ON_NOTIFY(arg0, arg1, arg2):
            #}}AFX_MSG_MAP
            def END_MESSAGE_MAP():

                def IMPLEMENT_DYNAMIC(arg0, arg1):
                    def __init__(self, pParent=None*/):
                        super().__init__()  # was a C++ initializer list: CDialog(CInstancePropertyDialog::IDD, pParent)
                        m_pPropertyTree = None

def __del__(self):
    if m_pPropertyTree != None:
        del m_pPropertyTree

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    SetEntity( None )

    return True


def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    if m_pPropertyTree == None:
        return

    # resize the control to always fit the dialog
    if .IsWindow( m_pPropertyTree.GetSafeHwnd() ):
        m_pPropertyTree.SetWindowPos(None, -1, -1, cx, cy, 0)


def SetEntity(self, pEntity) -> "BOOL":
    if m_pPropertyTree != None:
        del m_pPropertyTree
        m_pPropertyTree = None

    if pEntity == None:
        return True

    match pEntity.GetType():
        case E_ENTITY_TYPE_ATOMIC:
            m_pPropertyTree = CAtomicEntityPropertyTree

            break

        case E_ENTITY_TYPE_CLUMP:
            m_pPropertyTree = CClumpEntityPropertyTree

            break

        case E_ENTITY_TYPE_LIGHT:
            m_pPropertyTree = CLightEntityPropertyTree

            break

        case E_ENTITY_TYPE_CAMERA:
            m_pPropertyTree = CCameraEntityPropertyTree

            break

        case E_ENTITY_TYPE_ANIMATION:
            m_pPropertyTree = CAnimationEntityPropertyTree

            break

        case _:
            m_pPropertyTree = CEntityPropertyTree

    if m_pPropertyTree == None:
        return False

    return m_pPropertyTree.Create( self, pEntity )

def UpdateEntity(self, pEntity) -> "BOOL":
    if m_pPropertyTree != None:
        return m_pPropertyTree.Update( pEntity )
    else:
        return False

def OnItemChanged(self, pNotifyStruct, plResult) -> None:
    pNMPropTree = pNotifyStruct

    if pNMPropTree.pItem:
        m_pPropertyTree.Apply( pNMPropTree.pItem )

    *plResult = 0

# CInstancePropertyDialog 메시지 처리기입니다.
