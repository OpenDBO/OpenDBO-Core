# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/AssetObjectTreeCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/AssetObjectTreeCtrl.cpp` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AssetObjectTreeCtrl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from WorldEditor import *  # noqa: F403 (it is fine)
from AssetObjectTreeCtrl import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from CEditorApplication import *  # noqa: F403 (it is fine)

from UserMsg import *  # noqa: F403 (it is fine)


# CAssetObjectTreeCtrl

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_pAseetObjectView = self

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_MESSAGE(arg0, arg1):
            def ON_NOTIFY_REFLECT(arg0, arg1):
                def END_MESSAGE_MAP():


                    def AddTreeItem(self, hParent, strName, pData, hInsertAfter) -> "HTREEITEM":
                        hItem = InsertItem( strName, hParent, hInsertAfter )

                        SetItemData( hItem, pData )

                        return hItem

def AddPropertyGroup(self, pGroupName, eType) -> None:
    hGroup = AddTreeItem( None, pGroupName, None )

    # the container map is sorted by name, so the items are appended in that order
    rMapProp = CNtlPLPropertyContainer.GetInstance().Gets( eType )

    for p in :iterator it = rMapProp.begin(); it != rMapProp.end(); it += 1:
        AddTreeItem( hGroup, it.second.GetName(), it.second )

def OnAssetData(self, wParam, lParam) -> "LRESULT":
    SetRedraw( False )

    # Object: the engine property has no category anymore, so the objects are grouped by the prefix of their
    # name (00_, D1_, TENKAICHI_ ...), as the object palette of NtlWE groups them

    hObjectGroup = AddTreeItem( None, "[Object]", None )

    dict mapPrefixGroup
    rMapObjectProp = CNtlPLPropertyContainer.GetInstance().Gets( PLENTITY_OBJECT )

    for p in :iterator it = rMapObjectProp.begin(); it != rMapObjectProp.end(); it += 1:
        pName = it.second.GetName()
        pSeparator = strchr( pName, '_' )
        strPrefix = ( pSeparator != None and pSeparator != pName ) ? str( pName, pSeparator - pName ) : str( "ETC" )

        hPrefixGroup = mapPrefixGroup[strPrefix]
        if hPrefixGroup == None:
            hPrefixGroup = AddTreeItem( hObjectGroup, strPrefix.c_str(), None, TVI_SORT )

        AddTreeItem( hPrefixGroup, pName, it.second )

    # Light

    AddTreeItem( None, "[Light]", None )

    # Effect, Character

    AddPropertyGroup( "[Effect]", PLENTITY_EFFECT )
    AddPropertyGroup( "[Character]", PLENTITY_CHARACTER )

    SetRedraw( True )
    Invalidate()

    return True

def OnSize(self, nType, cx, cy) -> None:
    CTreeCtrl.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

def OnNMClick(self, pNMHDR, pResult) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    dwMousePos = GetMessagePos()  # retrieve mouse cursor position when msg was sent
    CPoint MousePos(GET_X_LPARAM(dwMousePos), GET_Y_LPARAM(dwMousePos))  # ..and put into point structure
    ScreenToClient(MousePos)  # make coords local to tree client area

    htFlags = 0
    hItem = HitTest(MousePos, htFlags)  # See where the click was on

    if hItem != 0:
        pProp = GetItemData( hItem )

        if pProp != None:
            g_pEngineApp.SelectItem( E_ITEM_TYPE_PROPERTY, pProp )

    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    *pResult = 0
