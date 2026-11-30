#include "stdafx.h"
#include "PropertyGridItems.h"

#include <algorithm>

// CMFCPropertyGridProperty::m_dwFlags bit for the "..." button, defined only in the MFC sources
#define PROP_HAS_BUTTON     0x0002

//////////////////////////////////////////////////////////////////////////
// CPropertyGridConstraints

void CPropertyGridConstraints::AddConstraint(LPCTSTR szName, int nData)
{
    SConstraint constraint;
    constraint.strName = szName;
    constraint.nData = nData;
    m_vecConstraints.push_back(constraint);

    m_pItem->OnAddConstraint(szName, nData);
}

void CPropertyGridConstraints::RemoveAll()
{
    m_vecConstraints.clear();
    m_pItem->OnRemoveAllConstraints();
}

void CPropertyGridConstraints::SetCurrent(int nIndex)
{
    if(nIndex < 0 || nIndex >= GetCount())
        return;

    CPropertyGridItemEnum* pEnum = DYNAMIC_DOWNCAST(CPropertyGridItemEnum, m_pItem);
    if(pEnum)
        pEnum->SetEnum(m_vecConstraints[nIndex].nData);
    else
        m_pItem->SetString(m_vecConstraints[nIndex].strName);
}

void CPropertyGridConstraints::Sort()
{
    std::stable_sort(m_vecConstraints.begin(), m_vecConstraints.end(),
                     [](const SConstraint& lhs, const SConstraint& rhs) { return lhs.strName.Compare(rhs.strName) < 0; });

    m_pItem->OnRemoveAllConstraints();
    for(size_t i = 0; i < m_vecConstraints.size(); ++i)
        m_pItem->OnAddConstraint(m_vecConstraints[i].strName, m_vecConstraints[i].nData);
}

LPCTSTR CPropertyGridConstraints::FindName(int nData) const
{
    for(size_t i = 0; i < m_vecConstraints.size(); ++i)
    {
        if(m_vecConstraints[i].nData == nData)
            return m_vecConstraints[i].strName;
    }

    return NULL;
}

BOOL CPropertyGridConstraints::FindData(const CString& strName, int& nData) const
{
    for(size_t i = 0; i < m_vecConstraints.size(); ++i)
    {
        if(m_vecConstraints[i].strName == strName)
        {
            nData = m_vecConstraints[i].nData;
            return TRUE;
        }
    }

    return FALSE;
}

//////////////////////////////////////////////////////////////////////////
// CPropertyGridItem

IMPLEMENT_DYNAMIC(CPropertyGridItem, CMFCPropertyGridProperty)

#pragma warning(push)
#pragma warning(disable : 4355)     // the constraints only keep the pointer

CPropertyGridItem::CPropertyGridItem(const CString& strCaption, LPCTSTR szValue)
: CMFCPropertyGridProperty(strCaption, COleVariant(szValue))
, m_constraints(this)
, m_bHidden(FALSE)
, m_bNestedExpanded(FALSE)
, m_pNestedOwner(NULL)
{
    SplitCaption();
}

CPropertyGridItem::CPropertyGridItem(const CString& strCaption, const COleVariant& value)
: CMFCPropertyGridProperty(strCaption, value)
, m_constraints(this)
, m_bHidden(FALSE)
, m_bNestedExpanded(FALSE)
, m_pNestedOwner(NULL)
{
    SplitCaption();
}

CPropertyGridItem::CPropertyGridItem(const CString& strGroupName, BOOL bValueList)
: CMFCPropertyGridProperty(strGroupName, 0, bValueList)
, m_constraints(this)
, m_bHidden(FALSE)
, m_bNestedExpanded(FALSE)
, m_pNestedOwner(NULL)
{
}

#pragma warning(pop)

void CPropertyGridItem::SplitCaption()
{
    // "Name\nDescription", as the captions of the Codejock grid: the description shows under the grid
    CString strName = GetName();
    int nBreak = strName.Find(_T('\n'));
    if(nBreak < 0)
        return;

    SetDescription(strName.Mid(nBreak + 1));
    SetName(strName.Left(nBreak), FALSE);
}

BOOL CPropertyGridItem::AddChild(CPropertyGridItem* pItem)
{
    if(IsGroup())
    {
        AddSubItem(pItem);
    }
    else
    {
        // only groups hold sub items in the MFC grid: the child goes below this item in the same group,
        // and Expand/Collapse of this item shows or hides it
        CPropertyGridItem* pParent = DYNAMIC_DOWNCAST(CPropertyGridItem, GetParent());
        ASSERT(pParent != NULL);
        if(pParent == NULL)
        {
            delete pItem;
            return FALSE;
        }

        CString strName = _T("    ");
        strName += pItem->GetName();
        pItem->SetName(strName, FALSE);

        pParent->AddSubItem(pItem);
        pItem->m_pNestedOwner = this;
        m_vecNested.push_back(pItem);
    }

    // AddSubItem gives the grid only to the item itself: children it was built with before need it too
    if(pItem->m_pWndList != NULL)
        pItem->SetOwnerList(pItem->m_pWndList);

    pItem->UpdateVisibility(FALSE);
    return TRUE;
}

void CPropertyGridItem::SetHidden(BOOL bHidden)
{
    m_bHidden = bHidden;
    UpdateVisibility(TRUE);
}

void CPropertyGridItem::Expand()
{
    if(IsGroup())
    {
        CMFCPropertyGridProperty::Expand(TRUE);
        return;
    }

    m_bNestedExpanded = TRUE;
    UpdateVisibility(TRUE);
}

void CPropertyGridItem::Collapse()
{
    if(IsGroup())
    {
        CMFCPropertyGridProperty::Expand(FALSE);
        return;
    }

    m_bNestedExpanded = FALSE;
    UpdateVisibility(TRUE);
}

void CPropertyGridItem::UpdateVisibility(BOOL bAdjustLayout)
{
    // the grid shows every sub item of a shown group, an item hidden on its own stays hidden here
    BOOL bShow = !m_bHidden;
    if(bShow && GetParent() != NULL && !GetParent()->IsVisible())
        bShow = FALSE;
    if(bShow && m_pNestedOwner != NULL && (!m_pNestedOwner->IsVisible() || !m_pNestedOwner->m_bNestedExpanded))
        bShow = FALSE;

    m_bIsVisible = bShow;

    for(int i = 0; i < GetSubItemsCount(); ++i)
    {
        CMFCPropertyGridProperty* pSubItem = GetSubItem(i);
        CPropertyGridItem* pItem = DYNAMIC_DOWNCAST(CPropertyGridItem, pSubItem);
        if(pItem)
            pItem->UpdateVisibility(FALSE);
        else
            pSubItem->Show(bShow, FALSE);
    }

    for(size_t i = 0; i < m_vecNested.size(); ++i)
        m_vecNested[i]->UpdateVisibility(FALSE);

    if(bAdjustLayout && m_pWndList != NULL && m_pWndList->GetSafeHwnd() != NULL)
        m_pWndList->AdjustLayout();
}

void CPropertyGridItem::SetComboList(BOOL bAllowEdit)
{
    AllowEdit(bAllowEdit);
}

CString CPropertyGridItem::GetString()
{
    const COleVariant& value = GetValue();
    if(value.vt == VT_BSTR)
        return CString(value.bstrVal);

    return FormatProperty();
}

void CPropertyGridItem::SetString(LPCTSTR szValue)
{
    SetValue(COleVariant(szValue ? szValue : _T("")));
}

void CPropertyGridItem::OnAddConstraint(LPCTSTR szName, int /*nData*/)
{
    AddOption(szName);
}

void CPropertyGridItem::OnRemoveAllConstraints()
{
    RemoveAllOptions();
}

void CPropertyGridItem::SetValueFromButton(const CString& strValue)
{
    if(!TextToVar(strValue))
        return;

    if(m_pWndInPlace != NULL)
        m_pWndInPlace->SetWindowText(FormatProperty());

    Redraw();

    // the grid only reports edits typed in the value field
    if(m_pWndList != NULL)
        m_pWndList->OnPropertyChanged(this);
}

//////////////////////////////////////////////////////////////////////////
// CPropertyGridItemBool

CPropertyGridItemBool::CPropertyGridItemBool(const CString& strCaption, BOOL bValue)
: CPropertyGridItem(strCaption, COleVariant((long)(bValue != FALSE), VT_BOOL))
{
}

void CPropertyGridItemBool::SetBool(BOOL bValue)
{
    SetValue(COleVariant((long)(bValue != FALSE), VT_BOOL));
}

//////////////////////////////////////////////////////////////////////////
// CPropertyGridItemEnum

IMPLEMENT_DYNAMIC(CPropertyGridItemEnum, CPropertyGridItem)

CPropertyGridItemEnum::CPropertyGridItemEnum(const CString& strCaption, int nValue)
: CPropertyGridItem(strCaption, _T(""))
, m_nValue(nValue)
{
    AllowEdit(FALSE);
}

void CPropertyGridItemEnum::SetEnum(int nValue)
{
    m_nValue = nValue;
    SetString(GetConstraints()->FindName(nValue));
}

BOOL CPropertyGridItemEnum::TextToVar(const CString& strText)
{
    if(!CPropertyGridItem::TextToVar(strText))
        return FALSE;

    int nValue = 0;
    if(GetConstraints()->FindData(strText, nValue))
        m_nValue = nValue;

    return TRUE;
}

void CPropertyGridItemEnum::OnAddConstraint(LPCTSTR szName, int nData)
{
    CPropertyGridItem::OnAddConstraint(szName, nData);

    // the value set before its name was known
    if(nData == m_nValue && GetString().IsEmpty())
        SetString(szName);
}

//////////////////////////////////////////////////////////////////////////
// CPropertyGridItemNumber, CPropertyGridItemDouble

CPropertyGridItemNumber::CPropertyGridItemNumber(const CString& strCaption, long nValue)
: CPropertyGridItem(strCaption, COleVariant(nValue))
{
}

CPropertyGridItemDouble::CPropertyGridItemDouble(const CString& strCaption, double fValue, LPCTSTR szFormat)
: CPropertyGridItem(strCaption, COleVariant(fValue))
, m_strFormat(szFormat)
{
}

CString CPropertyGridItemDouble::FormatProperty()
{
    CString strValue;
    strValue.Format(m_strFormat, GetValue().dblVal);
    return strValue;
}

//////////////////////////////////////////////////////////////////////////
// CPropertyGridItemColor

CPropertyGridItemColor::CPropertyGridItemColor(const CString& strCaption, COLORREF clr)
: CPropertyGridItem(strCaption, ColorToString(clr))
, m_clr(clr)
{
    m_dwFlags |= PROP_HAS_BUTTON;
}

CString CPropertyGridItemColor::ColorToString(COLORREF clr)
{
    CString strValue;
    strValue.Format(_T("%d, %d, %d"), GetRValue(clr), GetGValue(clr), GetBValue(clr));
    return strValue;
}

void CPropertyGridItemColor::SetColor(COLORREF clr)
{
    m_clr = clr;
    SetString(ColorToString(clr));
}

BOOL CPropertyGridItemColor::TextToVar(const CString& strText)
{
    int r = 0, g = 0, b = 0;
    if(_stscanf_s(strText, _T("%d , %d , %d"), &r, &g, &b) != 3)
        return FALSE;

    m_clr = RGB(min(max(r, 0), 255), min(max(g, 0), 255), min(max(b, 0), 255));
    return CPropertyGridItem::TextToVar(ColorToString(m_clr));
}

void CPropertyGridItemColor::OnDrawValue(CDC* pDC, CRect rect)
{
    // a sample of the color before the numbers
    CRect rcColor = rect;
    rcColor.DeflateRect(2, 2);
    rcColor.right = rcColor.left + rcColor.Height();
    pDC->FillSolidRect(rcColor, m_clr);
    pDC->Draw3dRect(rcColor, RGB(0, 0, 0), RGB(0, 0, 0));

    rect.left = rcColor.right + 2;
    CPropertyGridItem::OnDrawValue(pDC, rect);
}

void CPropertyGridItemColor::OnClickButton(CPoint /*point*/)
{
    m_bButtonIsDown = TRUE;
    Redraw();

    CColorDialog dlg(m_clr, CC_FULLOPEN, m_pWndList);
    if(dlg.DoModal() == IDOK)
        SetValueFromButton(ColorToString(dlg.GetColor()));

    m_bButtonIsDown = FALSE;
    Redraw();
}

//////////////////////////////////////////////////////////////////////////
// CPropertyGridItemFlags

IMPLEMENT_DYNAMIC(CPropertyGridItemFlags, CPropertyGridItem)

class CPropertyGridItemFlags::CFlagItem : public CPropertyGridItemBool
{
public:
    CFlagItem(const CString& strCaption, int nFlag)
    : CPropertyGridItemBool(strCaption)
    , m_nFlag(nFlag)
    {
    }

    int     m_nFlag;

protected:
    virtual BOOL TextToVar(const CString& strText)
    {
        if(!CPropertyGridItemBool::TextToVar(strText))
            return FALSE;

        // before the pane is told, so it reads the flags already in step
        CPropertyGridItemFlags* pFlags = DYNAMIC_DOWNCAST(CPropertyGridItemFlags, GetParent());
        if(pFlags)
            pFlags->OnFlagChanged(this);

        return TRUE;
    }
};

static BOOL IsSeveralBits(int nFlag)
{
    return (nFlag & (nFlag - 1)) != 0;
}

CPropertyGridItemFlags::CPropertyGridItemFlags(const CString& strCaption, int nFlags)
: CPropertyGridItem(strCaption, TRUE)
{
    AllowEdit(FALSE);
    SetFlags(nFlags);
}

CPropertyGridItemFlags::CFlagItem* CPropertyGridItemFlags::GetFlagItem(int nIndex) const
{
    return static_cast<CFlagItem*>(GetSubItem(nIndex));
}

void CPropertyGridItemFlags::SetID(UINT nID)
{
    CPropertyGridItem::SetID(nID);

    for(int i = 0; i < GetSubItemsCount(); ++i)
        GetFlagItem(i)->SetID(nID);
}

int CPropertyGridItemFlags::GetFlags()
{
    int nFlags = 0;
    for(int i = 0; i < GetSubItemsCount(); ++i)
    {
        CFlagItem* pFlag = GetFlagItem(i);
        if(pFlag->GetBool())
            nFlags |= pFlag->m_nFlag;
    }

    return nFlags;
}

void CPropertyGridItemFlags::SetFlags(int nFlags)
{
    for(int i = 0; i < GetSubItemsCount(); ++i)
    {
        CFlagItem* pFlag = GetFlagItem(i);
        pFlag->SetBool(pFlag->m_nFlag != 0 && (nFlags & pFlag->m_nFlag) == pFlag->m_nFlag);
    }

    Redraw();
}

void CPropertyGridItemFlags::OnFlagChanged(CFlagItem* pChanged)
{
    if(IsSeveralBits(pChanged->m_nFlag))
    {
        // checks or clears every flag it is made of
        for(int i = 0; i < GetSubItemsCount(); ++i)
        {
            CFlagItem* pFlag = GetFlagItem(i);
            if(pFlag != pChanged && (pFlag->m_nFlag & pChanged->m_nFlag) == pFlag->m_nFlag)
                pFlag->SetBool(pChanged->GetBool());
        }
    }

    // the flags of several bits follow the single ones
    int nFlags = 0;
    for(int i = 0; i < GetSubItemsCount(); ++i)
    {
        CFlagItem* pFlag = GetFlagItem(i);
        if(!IsSeveralBits(pFlag->m_nFlag) && pFlag->GetBool())
            nFlags |= pFlag->m_nFlag;
    }

    for(int i = 0; i < GetSubItemsCount(); ++i)
    {
        CFlagItem* pFlag = GetFlagItem(i);
        if(IsSeveralBits(pFlag->m_nFlag))
            pFlag->SetBool((nFlags & pFlag->m_nFlag) == pFlag->m_nFlag);
    }

    Redraw();
}

void CPropertyGridItemFlags::OnAddConstraint(LPCTSTR szName, int nData)
{
    CFlagItem* pFlag = new CFlagItem(szName, nData);
    if(AddChild(pFlag))
        pFlag->SetID(GetID());
}

void CPropertyGridItemFlags::OnRemoveAllConstraints()
{
    while(GetSubItemsCount() > 0)
    {
        CMFCPropertyGridProperty* pSubItem = GetSubItem(0);
        RemoveSubItem(pSubItem, TRUE);
    }
}

CString CPropertyGridItemFlags::FormatProperty()
{
    CString strValue;
    for(int i = 0; i < GetSubItemsCount(); ++i)
    {
        CFlagItem* pFlag = GetFlagItem(i);
        if(IsSeveralBits(pFlag->m_nFlag) || !pFlag->GetBool())
            continue;

        if(!strValue.IsEmpty())
            strValue += _T("; ");
        strValue += pFlag->GetName();
    }

    return strValue;
}

//////////////////////////////////////////////////////////////////////////
// CCustomItemSpin

CCustomItemSpin::CCustomItemSpin(const CString& strCaption, int nLower, int nUpper)
: CPropertyGridItemNumber(strCaption)
{
    EnableSpinControl(TRUE, nLower, nUpper);
}

//////////////////////////////////////////////////////////////////////////
// CCustomItemFileBox

CCustomItemFileBox::CCustomItemFileBox(const CString& strCaption, LPCTSTR szFilter)
: CPropertyGridItem(strCaption, _T(""))
, m_strFilter(szFilter)
{
    m_dwFlags |= PROP_HAS_BUTTON;
}

void CCustomItemFileBox::OnClickButton(CPoint /*point*/)
{
    m_bButtonIsDown = TRUE;
    Redraw();

    CFileDialog dlg(TRUE, NULL, GetString(), OFN_HIDEREADONLY | OFN_FILEMUSTEXIST, m_strFilter, m_pWndList);
    if(dlg.DoModal() == IDOK)
        SetValueFromButton(dlg.GetPathName());

    m_bButtonIsDown = FALSE;
    Redraw();
}

//////////////////////////////////////////////////////////////////////////
// CCustomItemOffset

CCustomItemOffset::CCustomItemOffset(const CString& strCaption, EType eType)
: CPropertyGridItem(strCaption, TRUE)
, m_pItemZ(NULL)
{
    m_pItemX = AddChildItem(new CPropertyGridItemDouble(_T("X")));
    m_pItemY = AddChildItem(new CPropertyGridItemDouble(_T("Y")));
    if(eType == TYPE_XYZ)
        m_pItemZ = AddChildItem(new CPropertyGridItemDouble(_T("Z")));
}

void CCustomItemOffset::SetID(UINT nID)
{
    CPropertyGridItem::SetID(nID);

    m_pItemX->SetID(nID);
    m_pItemY->SetID(nID);
    if(m_pItemZ)
        m_pItemZ->SetID(nID);
}

void CCustomItemOffset::SetOffset(float x, float y, float z)
{
    m_pItemX->SetDouble(x);
    m_pItemY->SetDouble(y);
    if(m_pItemZ)
        m_pItemZ->SetDouble(z);

    Redraw();
}

//////////////////////////////////////////////////////////////////////////
// CPropertyGrid

BOOL CPropertyGrid::Create(const RECT& rect, CWnd* pParentWnd, UINT nID)
{
    if(!CMFCPropertyGridCtrl::Create(WS_CHILD | WS_VISIBLE | WS_TABSTOP | WS_BORDER, rect, pParentWnd, nID))
        return FALSE;

    EnableHeaderCtrl(FALSE);
    EnableDescriptionArea(FALSE);
    SetVSDotNetLook(TRUE);
    MarkModifiedProperties(TRUE);
    return TRUE;
}

CPropertyGridItem* CPropertyGrid::AddCategory(LPCTSTR szName)
{
    CPropertyGridItem* pCategory = new CPropertyGridItem(szName, FALSE);
    AddProperty(pCategory, FALSE, FALSE);
    return pCategory;
}
