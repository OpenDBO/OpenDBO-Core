# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/TextureListCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/TextureListCtrl.cpp` (239 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TextureListCtrl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)

from TextureListCtrl import *  # noqa: F403 (it is fine)
from ..texturelistctrl import *  # noqa: F403 (it is fine)
from VenusImage import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from ..venusconfig import *  # noqa: F403 (it is fine)

from NtlResourceEffect import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)

from TextureLayer import *  # noqa: F403 (it is fine)
from EffectEditLayer import *  # noqa: F403 (it is fine)

from VenusAPI import *  # noqa: F403 (it is fine)

# CTextureListCtrl

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #	ON_WM_CONTEXTMENU()
    #	ON_COMMAND(POPUP_INSERT_TEXTURE, OnInsertTexture)
    #	ON_COMMAND(POPUP_DELETE_TEXTURE, OnDeleteTexture)
    def ON_NOTIFY_REFLECT(arg0, arg1):
        def END_MESSAGE_MAP():



            # CTextureListCtrl 메시지 처리기입니다.
            #void CTextureListCtrl::OnContextMenu(CWnd* /*pWnd*/, CPoint point)
            #{
            #	// TODO: 여기에 메시지 처리기 코드를 추가합니다.
            #	POSITION pos = GetFirstSelectedItemPosition();
            #
            #	CMenu menu;
            #	menu.CreatePopupMenu();
            #
            #	if(pos == NULL)
            #	{
            #		menu.AppendMenu(MF_STRING, POPUP_INSERT_TEXTURE, "&Insert Texture");
            #		menu.TrackPopupMenu(TPM_LEFTALIGN, point.x, point.y, this);
            #		return;
            #	}
            #
            #	menu.AppendMenu(MF_STRING, POPUP_INSERT_TEXTURE, "&Insert Texture");
            #//	menu.AppendMenu(MF_STRING, POPUP_DELETE_TEXTURE, "&Delete Texture");
            #	menu.TrackPopupMenu(TPM_LEFTALIGN, point.x, point.y, this);
            #}

            #void CTextureListCtrl::OnInsertTexture()
            #{
            #	// TODO: 여기에 명령 처리기 코드를 추가합니다.
            #	CFileDialog dlg(TRUE, NULL, "Venus", OFN_HIDEREADONLY|OFN_OVERWRITEPROMPT|OFN_ALLOWMULTISELECT, "Texture File|*.*");
            #	dlg.m_ofn.nMaxFile = 10000;
            #	dlg.m_ofn.lpstrFile = NTL_NEW TCHAR[10000];
            #	memset(dlg.m_ofn.lpstrFile, 0, sizeof(TCHAR) * 10000);
            #
            #	CString strWorkingFolder;
            #	strWorkingFolder.Format("%s\\Textures\\Effect\\", CVenusConfig::GetInstance().m_strMainPath.c_str());
            #	dlg.m_ofn.lpstrInitialDir = strWorkingFolder;
            #	if (dlg.DoModal() == IDOK)
            #	{
            #		RwChar strCurrentPath[MAX_PATH];
            #		GetCurrentDirectory(MAX_PATH, strCurrentPath);
            #
            #		CVenusConfig::GetInstance().SetMainDirectory();
            #
            #        POSITION pos = dlg.GetStartPosition();
            #        while(pos)
            #        {
            #            CString strPathName = dlg.GetNextPathName(pos);
            #            CString strFileName  = strPathName.Right(strPathName.GetLength() - (strlen(strCurrentPath) + 1));
            #
            #			RwChar strDirectory[MAX_PATH];
            #			NTL_ASSERTE(strPathName.GetLength() < MAX_PATH);
            #
            #			strcpy(strDirectory, strPathName);
            #
            #			strDirectory[strPathName.GetLength() - strFileName.GetLength()] = '\0';
            #
            #			RwTexture* pTexture = CVenusEffectManager::GetTextureInstance().CreateTexture(strDirectory, strFileName.GetBuffer(0));
            #//			InsertTexture(pTexture, strPathName);
            #		}
            #		BuildTextureList();
            #
            #		CEffectEditLayer* pView = (CEffectEditLayer*)gGetEditLayer(EDIT_LAYER_EFFECT_EDIT);
            #		pView->ResetPropertiesOnly();
            #	}
            #    NTL_ARRAY_DELETE(dlg.m_ofn.lpstrFile);
            #}

            #void CTextureListCtrl::OnDeleteTexture()
            #{
            #	// TODO: 여기에 명령 처리기 코드를 추가합니다.
            #	RwUInt32 result = AfxMessageBox("현재 텍스쳐 사용 여부에 대한 에러 체크를 하지 않는다 \n다른곳에서 사용하는 텍스쳐를 지울려고 하면 에러 날것이다\n그래도 지울것인가 ?", MB_OKCANCEL);
            #	if (result != IDOK) return;
            #
            #	POSITION pos = GetFirstSelectedItemPosition();
            #	if (pos == NULL) return;
            #
            #	RwInt32 nItem = GetNextSelectedItem(pos);
            #
            #	RwTexture* pTexture = reinterpret_cast<RwTexture*>(GetItemData(nItem));
            #	pTexture = CVenusEffectManager::GetTextureInstance().RemoveTexture(pTexture);
            #	RwTextureDestroy(pTexture);
            #
            #	BuildTextureList();
            #
            #	CEffectEditLayer* pView = (CEffectEditLayer*)gGetEditLayer(EDIT_LAYER_EFFECT_EDIT);
            #	pView->ResetPropertiesOnly();
            #}


            def OnInitControl(self) -> None:
                # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
                m_ImageList.Create(THUMBNAIL_WIDTH, THUMBNAIL_HEIGHT, ILC_COLOR24, 0, 1)
                SetImageList(m_ImageList, LVSIL_NORMAL)
                SetIconSpacing(80, 90)

def BuildTextureList(self) -> None:
    # reset our image list
    for i in range(0, m_ImageList.GetImageCount()):
        m_ImageList.Remove(i)
    DeleteAllItems()

    m_ImageList.SetImageCount(CNtlEffectSystemFreeList.m_TextureFileManager.size())
    SetRedraw(False)

    it: "CNtlResourceFileManager.smdef_Entity.iterator" = None
    for it in range(CNtlEffectSystemFreeList.m_TextureFileManager.m_smEntity.begin(), CNtlEffectSystemFreeList.m_TextureFileManager.m_smEntity.end()):
        strFileName = (*it).first.c_str()
        strPathName = (*it).second.c_str()
        InsertTexture(strFileName.c_str(), strPathName.c_str())

    SetRedraw(True)
    Invalidate()
def InsertTexture(self, strFileName, strPathName) -> None:
    nIndex = InsertItem(GetItemCount(), strFileName, GetItemCount())
    InsertTextureImage(nIndex, strPathName)

def InsertTextureImage(self, index, strPathName) -> "RwBool":
    image: "CVenusImage" = None
    if not image.Load(strPathName):
        return False

    # image bilinear scale
    CSize szPic(image.GetWidth(), image.GetHeight())
    x = 0, y = 0, cx = THUMBNAIL_WIDTH, cy = THUMBNAIL_HEIGHT
    ratio = szPic.cx/szPic.cy
    rcDest: "CRect" = None

    if szPic.cx >= THUMBNAIL_WIDTH or szPic.cy >= THUMBNAIL_HEIGHT:
        if ratio > 1:
            cy = (cy/ratio)
            y = (THUMBNAIL_HEIGHT-cy)/2
        elif ratio < 1:
            cx = (cx*ratio)
            x = (THUMBNAIL_WIDTH-cx)/2

        rcDest = CRect(x, y, x+cx, y+cy)
    else:
        x = (THUMBNAIL_WIDTH-szPic.cx)/2
        y = (THUMBNAIL_HEIGHT-szPic.cy)/2
        rcDest = CRect(x, y, x+szPic.cx, y+szPic.cy)
    image.Resize(rcDest.Width(), rcDest.Height())

    CClientDC dc(self)
    CBitmap bitmap, *pOldBitmap
    bitmap.CreateCompatibleBitmap(dc, THUMBNAIL_WIDTH, THUMBNAIL_HEIGHT)
    memDC: "CDC" = None
    memDC.CreateCompatibleDC(dc)
    pOldBitmap = memDC.SelectObject(bitmap)

    memDC.FillSolidRect(0, 0, THUMBNAIL_WIDTH, THUMBNAIL_HEIGHT, RGB(255,255,255))
    image.Draw(memDC.m_hDC, rcDest.left, rcDest.top, image.GetWidth(), image.GetHeight())

    memDC.SelectObject(pOldBitmap)

    m_ImageList.Replace(index, bitmap, None)

    bitmap.DeleteObject()

    return True


def OnLvnItemchanged(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    pos = GetFirstSelectedItemPosition()
    if pos == None:
        return

    nItem = GetNextSelectedItem(pos)

    strFileName = GetItemText(nItem, 0)

    NTL_ASSERTE(CNtlEffectSystemFreeList.m_TextureFileManager.IsFile(strFileName.GetBuffer(0)))
    strPathName = CNtlEffectSystemFreeList.m_TextureFileManager.GetPathName(strFileName.GetBuffer(0))

    pLayer = gGetEditLayer(EDIT_LAYER_TEXTURE)
    pLayer.CreateBitmap(strPathName.c_str())
    *pResult = 0
