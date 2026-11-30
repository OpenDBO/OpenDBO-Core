#include "stdafx.h"
#include "ResizeFormView.h"
#include "UITheme.h"

IMPLEMENT_DYNAMIC(CResizeFormView, CFormView)

BEGIN_MESSAGE_MAP(CResizeFormView, CFormView)
    ON_WM_SIZE()
    ON_WM_CTLCOLOR()
    ON_WM_ERASEBKGND()
END_MESSAGE_MAP()

CResizeFormView::CResizeFormView(UINT nIDTemplate)
: CFormView(nIDTemplate)
, m_sizeTemplate(0, 0)
{
}

void CResizeFormView::SetResize(UINT nID, const SResizePoint& ptTopLeft, const SResizePoint& ptBottomRight)
{
    CWnd* pControl = GetDlgItem(nID);
    if(pControl == NULL)
        return;

    // the scroll sizes of the form view are the size of the dialog template
    if(m_sizeTemplate.cx == 0 && m_sizeTemplate.cy == 0)
        m_sizeTemplate = GetTotalSize();

    SResizeItem item;
    item.nID = nID;
    item.ptTopLeft = ptTopLeft;
    item.ptBottomRight = ptBottomRight;

    pControl->GetWindowRect(&item.rcTemplate);
    ScreenToClient(&item.rcTemplate);
    item.rcTemplate.OffsetRect(GetScrollPosition());

    m_vecItems.push_back(item);

    Reposition();
}

void CResizeFormView::OnSize(UINT nType, int cx, int cy)
{
    CFormView::OnSize(nType, cx, cy);

    Reposition();
}

BOOL CResizeFormView::OnNotify(WPARAM wParam, LPARAM lParam, LRESULT* pResult)
{
    // the check boxes and radios of the dark look
    if(UITheme::DrawButton((NMHDR*)lParam, pResult))
        return TRUE;

    return CFormView::OnNotify(wParam, lParam, pResult);
}

HBRUSH CResizeFormView::OnCtlColor(CDC* pDC, CWnd* pWnd, UINT nCtlColor)
{
    HBRUSH hBrush = UITheme::CtlColor(pDC, pWnd, nCtlColor);
    return hBrush ? hBrush : CFormView::OnCtlColor(pDC, pWnd, nCtlColor);
}

BOOL CResizeFormView::OnEraseBkgnd(CDC* pDC)
{
    return UITheme::EraseBackground(this, pDC) || CFormView::OnEraseBkgnd(pDC);
}

void CResizeFormView::Reposition()
{
    if(m_vecItems.empty() || GetSafeHwnd() == NULL)
        return;

    CRect rcClient;
    GetClientRect(&rcClient);

    const float fGrowX = (float)max(0, rcClient.Width() - m_sizeTemplate.cx);
    const float fGrowY = (float)max(0, rcClient.Height() - m_sizeTemplate.cy);
    const CPoint ptScroll = GetScrollPosition();

    HDWP hDwp = ::BeginDeferWindowPos((int)m_vecItems.size());
    for(size_t i = 0; i < m_vecItems.size(); ++i)
    {
        const SResizeItem& item = m_vecItems[i];

        CWnd* pControl = GetDlgItem(item.nID);
        if(pControl == NULL)
            continue;

        CRect rc = item.rcTemplate;
        rc.left     += (int)(fGrowX * item.ptTopLeft.fX);
        rc.top      += (int)(fGrowY * item.ptTopLeft.fY);
        rc.right    += (int)(fGrowX * item.ptBottomRight.fX);
        rc.bottom   += (int)(fGrowY * item.ptBottomRight.fY);
        rc.OffsetRect(-ptScroll);

        if(hDwp)
            hDwp = ::DeferWindowPos(hDwp, pControl->GetSafeHwnd(), NULL, rc.left, rc.top, rc.Width(), rc.Height(), SWP_NOZORDER | SWP_NOACTIVATE);
    }

    if(hDwp)
        ::EndDeferWindowPos(hDwp);

    Invalidate();
}
