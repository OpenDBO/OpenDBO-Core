#include "stdafx.h"
#include "ViewDockPane.h"

#include "UITheme.h"

// child id of the view, not AFX_IDW_PANE_FIRST so the frame never takes it for its own view
#define IDC_DOCK_PANE_VIEW      100

IMPLEMENT_DYNAMIC(CViewDockPane, CDockablePane)

BEGIN_MESSAGE_MAP(CViewDockPane, CDockablePane)
    ON_WM_CREATE()
    ON_WM_SIZE()
    ON_WM_SHOWWINDOW()
END_MESSAGE_MAP()

CViewDockPane::CViewDockPane()
: m_pFrame(NULL)
, m_pViewClass(NULL)
, m_pView(NULL)
{
}

BOOL CViewDockPane::Create(CFrameWnd* pFrame, UINT nID, CRuntimeClass* pViewClass, const CSize& size, DWORD dwAlign)
{
    m_pFrame = pFrame;
    m_pViewClass = pViewClass;

    CString strCaption;
    strCaption.LoadString(nID);

    const DWORD dwPaneStyle = AFX_CBRS_FLOAT | AFX_CBRS_CLOSE | AFX_CBRS_RESIZE | AFX_CBRS_AUTOHIDE;

    return CDockablePane::Create(strCaption, pFrame, CRect(CPoint(0, 0), size), TRUE, nID,
                                 WS_CHILD | WS_VISIBLE | WS_CLIPSIBLINGS | WS_CLIPCHILDREN | dwAlign | CBRS_FLOAT_MULTI,
                                 AFX_CBRS_REGULAR_TABS, dwPaneStyle);
}

int CViewDockPane::OnCreate(LPCREATESTRUCT lpCreateStruct)
{
    if(CDockablePane::OnCreate(lpCreateStruct) == -1)
        return -1;

    m_pView = DYNAMIC_DOWNCAST(CView, m_pViewClass->CreateObject());
    if(m_pView == NULL)
        return -1;

    // no document: the panes keep their state themselves
    CCreateContext context;
    context.m_pCurrentFrame = m_pFrame;

    DWORD dwStyle = WS_CHILD;
    if(GetStyle() & WS_VISIBLE)
        dwStyle |= WS_VISIBLE;

    // WM_INITIALUPDATE comes from the frame, it sends it to all its descendants once it is created
    if(!m_pView->Create(NULL, NULL, dwStyle, CRect(0, 0, 0, 0), this, IDC_DOCK_PANE_VIEW, &context))
    {
        // a view deletes itself when its window goes
        m_pView = NULL;
        return -1;
    }

    // the controls of the dialog template take the look now, the ones made at the initial update when the frame is done
    UITheme::ApplyToWindow(m_pView->GetSafeHwnd());

    return 0;
}

void CViewDockPane::OnSize(UINT nType, int cx, int cy)
{
    CDockablePane::OnSize(nType, cx, cy);

    if(m_pView && m_pView->GetSafeHwnd())
        m_pView->SetWindowPos(NULL, 0, 0, cx, cy, SWP_NOZORDER | SWP_NOACTIVATE);
}

void CViewDockPane::OnShowWindow(BOOL bShow, UINT nStatus)
{
    CDockablePane::OnShowWindow(bShow, nStatus);

    if(m_pView && m_pView->GetSafeHwnd())
        m_pView->ShowWindow(bShow ? SW_SHOWNOACTIVATE : SW_HIDE);
}
