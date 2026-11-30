#include "StdAfx.h"
#include "resource.h"
#include "ExTreeCtrl.h"
#include "NtlDebug.h"

CExTreeCtrl::CExTreeCtrl(void)
{
    m_bDrag = FALSE;
    m_hCurItem = NULL;
    m_bMultiSelect = FALSE;
}

CExTreeCtrl::~CExTreeCtrl(void)
{
}
BEGIN_MESSAGE_MAP(CExTreeCtrl, CTreeCtrl)
    ON_NOTIFY_REFLECT(TVN_BEGINDRAG, &CExTreeCtrl::OnTvnBegindrag)
    ON_NOTIFY_REFLECT_EX(TVN_DELETEITEM, &CExTreeCtrl::OnTvnDeleteitem)
    ON_NOTIFY_REFLECT(NM_CUSTOMDRAW, &CExTreeCtrl::OnNMCustomdraw)
    ON_WM_MOUSEMOVE()
    ON_WM_LBUTTONDOWN()
    ON_WM_LBUTTONUP()
    ON_WM_KEYDOWN()
END_MESSAGE_MAP()

BOOL CExTreeCtrl::OnTvnDeleteitem(NMHDR *pNMHDR, LRESULT *pResult)
{
    LPNMTREEVIEW pNMTreeView = reinterpret_cast<LPNMTREEVIEW>(pNMHDR);
    m_mapItemColor.erase(pNMTreeView->itemOld.hItem);

    *pResult = 0;
    return FALSE;   // the parent gets it too
}

void CExTreeCtrl::OnNMCustomdraw(NMHDR *pNMHDR, LRESULT *pResult)
{
    NMTVCUSTOMDRAW* pCustomDraw = reinterpret_cast<NMTVCUSTOMDRAW*>(pNMHDR);
    *pResult = CDRF_DODEFAULT;

    switch(pCustomDraw->nmcd.dwDrawStage)
    {
    case CDDS_PREPAINT:
        if(!m_mapItemColor.empty())
            *pResult = CDRF_NOTIFYITEMDRAW;
        break;
    case CDDS_ITEMPREPAINT:
        {
            std::map<HTREEITEM, COLORREF>::const_iterator it = m_mapItemColor.find((HTREEITEM)pCustomDraw->nmcd.dwItemSpec);
            if(it != m_mapItemColor.end() && !(pCustomDraw->nmcd.uItemState & CDIS_SELECTED))
                pCustomDraw->clrText = it->second;
        }
        break;
    }
}

void CExTreeCtrl::OnLButtonDown(UINT nFlags, CPoint point)
{
    UINT uHitFlags = 0;
    HTREEITEM hItem = HitTest(point, &uHitFlags);
    if(!m_bMultiSelect || hItem == NULL || !(uHitFlags & TVHT_ONITEM))
    {
        CTreeCtrl::OnLButtonDown(nFlags, point);
        return;
    }

    if(nFlags & MK_CONTROL)
    {
        // adds or removes the item, the focused selection stays
        BOOL bSelected = (GetItemState(hItem, TVIS_SELECTED) & TVIS_SELECTED) != 0;
        SetItemState(hItem, bSelected ? 0 : TVIS_SELECTED, TVIS_SELECTED);
        SetFocus();
        return;
    }

    if(nFlags & MK_SHIFT)
    {
        SelectRange(GetSelectedItem(), hItem);
        SetFocus();
        return;
    }

    // a plain click keeps the selection while it may start dragging it, it selects only the item otherwise
    BOOL bWasSelected = (GetItemState(hItem, TVIS_SELECTED) & TVIS_SELECTED) != 0;
    if(!bWasSelected)
        SelectAll(FALSE);

    m_bDrag = FALSE;
    CTreeCtrl::OnLButtonDown(nFlags, point);   // returns once the button is up or a drag began

    if(!m_bDrag)
    {
        SelectAll(FALSE);
        HTREEITEM hSelected = GetSelectedItem();
        if(hSelected)
            SetItemState(hSelected, TVIS_SELECTED, TVIS_SELECTED);
    }
}

HTREEITEM CExTreeCtrl::GetNextItemInOrder(HTREEITEM hItem)
{
    HTREEITEM hChild = GetChildItem(hItem);
    if(hChild)
        return hChild;

    while(hItem)
    {
        HTREEITEM hSibling = GetNextSiblingItem(hItem);
        if(hSibling)
            return hSibling;

        hItem = GetParentItem(hItem);
    }

    return NULL;
}

HTREEITEM CExTreeCtrl::GetFirstSelectedItem()
{
    for(HTREEITEM hItem = GetRootItem(); hItem; hItem = GetNextItemInOrder(hItem))
    {
        if(GetItemState(hItem, TVIS_SELECTED) & TVIS_SELECTED)
            return hItem;
    }

    return NULL;
}

HTREEITEM CExTreeCtrl::GetNextSelectedItem(HTREEITEM hItem)
{
    for(hItem = GetNextItemInOrder(hItem); hItem; hItem = GetNextItemInOrder(hItem))
    {
        if(GetItemState(hItem, TVIS_SELECTED) & TVIS_SELECTED)
            return hItem;
    }

    return NULL;
}

void CExTreeCtrl::SelectAll(BOOL bSelect)
{
    for(HTREEITEM hItem = GetRootItem(); hItem; hItem = GetNextItemInOrder(hItem))
        SetItemState(hItem, bSelect ? TVIS_SELECTED : 0, TVIS_SELECTED);
}

void CExTreeCtrl::SelectRange(HTREEITEM hFrom, HTREEITEM hTo)
{
    SelectAll(FALSE);

    if(hFrom == NULL)
        hFrom = hTo;

    // the shown items between the two, in the order they are shown
    BOOL bInRange = FALSE;
    for(HTREEITEM hItem = GetFirstVisibleItem(); hItem; hItem = GetNextVisibleItem(hItem))
    {
        const BOOL bEnd = (hItem == hFrom || hItem == hTo);
        if(bEnd || bInRange)
            SetItemState(hItem, TVIS_SELECTED, TVIS_SELECTED);

        if(bEnd && (hFrom != hTo))
            bInRange = !bInRange;

        if(bEnd && !bInRange)
            break;
    }
}

HTREEITEM CExTreeCtrl::FindItem(LPCTSTR szSearch, BOOL bCaseSensitive, BOOL /*bDownDir*/, BOOL bWholeWord)
{
    CString strSearch = szSearch;
    if(!bCaseSensitive)
        strSearch.MakeLower();

    for(HTREEITEM hItem = GetRootItem(); hItem; hItem = GetNextItemInOrder(hItem))
    {
        CString strText = GetItemText(hItem);
        if(!bCaseSensitive)
            strText.MakeLower();

        if(bWholeWord ? (strText == strSearch) : (strText.Find(strSearch) >= 0))
            return hItem;
    }

    return NULL;
}

void CExTreeCtrl::OnTvnBegindrag(NMHDR *pNMHDR, LRESULT *pResult)
{
    LPNMTREEVIEW pNMTreeView = reinterpret_cast<LPNMTREEVIEW>(pNMHDR);
    
    // 마우스 커서를 드래깅 모드로 변경
    if(pNMTreeView->itemNew.hItem)
    {
        SetClassLongPtr(this->m_hWnd, GCLP_HCURSOR, (LONG_PTR)AfxGetApp()->LoadCursor(IDC_CURSOR1));
        m_bDrag = TRUE;
        SetCapture();
    }

    *pResult = 0;
}

void CExTreeCtrl::OnMouseMove(UINT nFlags, CPoint point)
{
    if(m_bDrag)
    {
        if(point.y <= 0 && m_hCurItem)
        {
            m_hCurItem = GetPrevVisibleItem(m_hCurItem);            
        }        
        else
        {
            m_hCurItem = HitTest(point);            
        }   

        if(m_hCurItem)
        {
            SelectDropTarget(m_hCurItem);  
            EnsureVisible(m_hCurItem);
        }
    }

    CTreeCtrl::OnMouseMove(nFlags, point);
}

void CExTreeCtrl::OnLButtonUp(UINT nFlags, CPoint point)
{
    //커서를 원래대로 변경
    SetClassLongPtr(this->m_hWnd, GCLP_HCURSOR, (LONG_PTR)LoadCursor(NULL, IDC_ARROW));

    if(m_bDrag && m_hCurItem)
    {
        ReleaseCapture();
        
        m_bDrag = FALSE;

        int nImageIndex = 0, nSelectImageIndex = 0;
        GetItemImage(m_hCurItem, nImageIndex, nSelectImageIndex);
        if(nImageIndex == 0) // 폴더 밑에만 이동이 가능하다
        {
            OnMoveItem(GetFirstSelectedItem(), m_hCurItem);            
        }
        
        SelectDropTarget(NULL);
    }

    CTreeCtrl::OnLButtonUp(nFlags, point);
}

void CExTreeCtrl::OnMoveItem(HTREEITEM hItem, HTREEITEM hParentItem, BOOL bRecrusive)
{
    while(hItem)
    {
        if(hItem == hParentItem)
        {
            hItem = GetNextSelectedItem(hItem);
            continue;
        }
            
        int nImageIndex = 0, nSelectedImage = 0;
        GetItemImage(hItem, nImageIndex, nSelectedImage);
        CString strItemName = GetItemText(hItem);

        TV_INSERTSTRUCT sTvStruct;
        sTvStruct.hParent = hParentItem;
        sTvStruct.hInsertAfter = TVI_SORT;
        sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE;
        sTvStruct.item.iImage = nImageIndex;
        sTvStruct.item.iSelectedImage = nSelectedImage;
        sTvStruct.item.pszText = (LPSTR)(LPCSTR)strItemName;    
        HTREEITEM hNewItem = InsertItem(&sTvStruct);        

        HTREEITEM hDeleteItem = hItem;

        if(ItemHasChildren(hItem))
        {
            OnMoveItem(GetChildItem(hItem), hNewItem, TRUE);
        }

        if(bRecrusive)
        {
            hItem = GetNextSiblingItem(hItem);
        }
        else
        {
            hItem = GetNextSelectedItem(hItem);
        }
        
        DeleteItem(hDeleteItem);        

        if(!hItem && !bRecrusive)
        {
            SelectItem(hNewItem);
            break;
        }
    }
}

void CExTreeCtrl::GetAllChildNode(HTREEITEM hItem, TREEITEM_VECTOR& vTreeItem)
{
    while (hItem)
    {
        vTreeItem.push_back(hItem);

        if (ItemHasChildren(hItem))
        {
            GetAllChildNode(GetChildItem(hItem), vTreeItem);  //재귀호출
        } 

        hItem = GetNextSiblingItem(hItem);
    }    
}

void CExTreeCtrl::SaveTree(const char* szFileName)
{
    if(!szFileName)
        return;
    
    CNtlMTXml xmlSave;
    xmlSave.CreateXML((LPSTR)(LPCSTR)GetItemText(GetRootItem()));

    TREEITEM_VECTOR vTreeItem;
    GetAllChildNode(GetRootItem(), vTreeItem);
    for(size_t i = 0; i < vTreeItem.size(); ++i)
    {
        HTREEITEM pItem = GetParentItem(vTreeItem[i]);
        if(!pItem)
            continue;
        int nImage = 0, nSelectedImage = 0;
        GetItemImage(vTreeItem[i], nImage, nSelectedImage);
        CString sParentName = GetItemText(pItem);
        CString sItemName = GetItemText(vTreeItem[i]);

        if(sItemName != "New Script")   // Save it only when it is not New Script.
        {
            // Add to XML.
            if(nImage == 0)    // folder
            {
                xmlSave.AddFolderNode((LPSTR)(LPCSTR)sParentName, (LPSTR)(LPCSTR)sItemName);
            }
            else  // script
            {
                xmlSave.AddScriptNode((LPSTR)(LPCSTR)sParentName, (LPSTR)(LPCSTR)sItemName);
            }        
        }
    }
    xmlSave.Save((char*)szFileName);  

}

void CExTreeCtrl::LoadTree(const char* szFileName)
{
    if(!szFileName)
        return;

    CNtlMTXml xmlLoad;
	
    xmlLoad.LoadTreeXML((char*)szFileName, &m_itemNode);

    DeleteAllItems();
    InsertItemRecursive(&m_itemNode, NULL);

    Expand(GetRootItem(), TVE_EXPAND);
}

void CExTreeCtrl::InsertItemRecursive(SItemNode* pItemNode, HTREEITEM hParentItem)
{
	// 자신을 추가한다.
	TV_INSERTSTRUCT sTvStruct;
	sTvStruct.hParent = hParentItem;
	sTvStruct.hInsertAfter = TVI_SORT;
	sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE;
	sTvStruct.item.pszText = (LPSTR)(LPCSTR)pItemNode->strNodeName;

	if(pItemNode->eNodeType == NODE_SCIRPT)
	{
		// 스크립트라면 자신을 추가하고 끝낸다.
		sTvStruct.item.iImage = 2;
		sTvStruct.item.iSelectedImage = 2;
		InsertItem(&sTvStruct);
	}
	else	// 폴더라면 자식들을 재귀로 돈다.
	{
		sTvStruct.item.iImage = 0;
		sTvStruct.item.iSelectedImage = 0;
		HTREEITEM hItem = InsertItem(&sTvStruct);

		for each(SItemNode* pChildNode in pItemNode->vecChildList)
		{
			if(pChildNode)
			{
				InsertItemRecursive(pChildNode, hItem);
			}
		}
	}	
}

void CExTreeCtrl::OnKeyDown(UINT nChar, UINT nRepCnt, UINT nFlags)
{
    // Del 키로 항목 삭제
    if(nChar == VK_DELETE)
    {
        HTREEITEM hItem = GetFirstSelectedItem();
        while(hItem)
        {
            HTREEITEM hTempItem = GetNextSelectedItem(hItem);
            DeleteItem(hItem);
            
            hItem = hTempItem;
        }
    }

    // moving with the keys selects only the item it goes to
    const BOOL bMoveKey = (nChar == VK_UP || nChar == VK_DOWN || nChar == VK_LEFT || nChar == VK_RIGHT ||
                           nChar == VK_HOME || nChar == VK_END || nChar == VK_PRIOR || nChar == VK_NEXT);
    if(m_bMultiSelect && bMoveKey)
        SelectAll(FALSE);

    CTreeCtrl::OnKeyDown(nChar, nRepCnt, nFlags);

    if(m_bMultiSelect && bMoveKey)
    {
        HTREEITEM hSelected = GetSelectedItem();
        if(hSelected)
            SetItemState(hSelected, TVIS_SELECTED, TVIS_SELECTED);
    }
}

void CExTreeCtrl::ResetBoldColor() 
{
    for(UINT i = 0; i < m_vBoldColorItem.size(); ++i)
    {
        SetItemBold(m_vBoldColorItem[i], FALSE);
        SetItemColor(m_vBoldColorItem[i], RGB(0, 0, 0));
    }

    m_vBoldColorItem.clear();
}

void CExTreeCtrl::SetItemBold( HTREEITEM hItem, BOOL bBold /*= TRUE*/ ) 
{
    if(!hItem)
        return;

    if(bBold)
    {
        m_vBoldColorItem.push_back(hItem);
    }

    SetItemState(hItem, bBold ? TVIS_BOLD : 0, TVIS_BOLD);
}
void CExTreeCtrl::SetItemColor( HTREEITEM hItem, COLORREF color ) 
{
    if(!hItem)
        return;

    // black is the default text color
    if(color != RGB(0, 0, 0))
    {
        m_vBoldColorItem.push_back(hItem);
        m_mapItemColor[hItem] = color;
    }
    else
    {
        m_mapItemColor.erase(hItem);
    }

    RECT rcItem;
    if(GetItemRect(hItem, &rcItem, FALSE))
        InvalidateRect(&rcItem, FALSE);
}
