#include "stdafx.h"
#include "PaneHost.h"

#include "UITheme.h"

// child id of a hosted view, not AFX_IDW_PANE_FIRST so the frame never takes it for its own view
#define IDC_PANE_HOST_VIEW		100

IMPLEMENT_DYNAMIC(CPaneHost, CDockablePane)

BEGIN_MESSAGE_MAP(CPaneHost, CDockablePane)
	ON_WM_SIZE()
END_MESSAGE_MAP()

CPaneHost::CPaneHost()
: m_pAttached(NULL)
{
}

BOOL CPaneHost::Create(CFrameWnd* pFrame, UINT nID, const CSize& size, DWORD dwAlign)
{
	CString strCaption;
	strCaption.LoadString(nID);

	const DWORD dwPaneStyle = AFX_CBRS_FLOAT | AFX_CBRS_CLOSE | AFX_CBRS_RESIZE | AFX_CBRS_AUTOHIDE;

	return CDockablePane::Create(strCaption, pFrame, CRect(CPoint(0, 0), size), TRUE, nID,
								 WS_CHILD | WS_VISIBLE | WS_CLIPSIBLINGS | WS_CLIPCHILDREN | dwAlign | CBRS_FLOAT_MULTI,
								 AFX_CBRS_REGULAR_TABS, dwPaneStyle);
}

void CPaneHost::Attach(CWnd* pWnd)
{
	if(pWnd == NULL || pWnd->GetSafeHwnd() == NULL)
		return;

	if(m_pAttached && m_pAttached != pWnd && m_pAttached->GetSafeHwnd())
		m_pAttached->ShowWindow(SW_HIDE);

	m_pAttached = pWnd;

	if(pWnd->GetParent() != this)
		pWnd->SetParent(this);

	Layout();
	pWnd->ShowWindow(SW_SHOW);
}

CView* CPaneHost::AttachView(CFrameWnd* pFrame, CRuntimeClass* pViewClass)
{
	CView* pView = NULL;

	std::map<CRuntimeClass*, CView*>::iterator it = m_mapViews.find(pViewClass);
	if(it != m_mapViews.end() && ::IsWindow(it->second->GetSafeHwnd()))
	{
		pView = it->second;
	}
	else
	{
		pView = DYNAMIC_DOWNCAST(CView, pViewClass->CreateObject());
		if(pView == NULL)
			return NULL;

		// no document: the panes keep their state themselves
		CCreateContext context;
		context.m_pCurrentFrame = pFrame;

		if(!pView->Create(NULL, NULL, WS_CHILD, CRect(0, 0, 0, 0), this, IDC_PANE_HOST_VIEW, &context))
			return NULL;	// a view deletes itself when its window goes

		m_mapViews[pViewClass] = pView;

		UITheme::ApplyToWindow(pView->GetSafeHwnd());
		pView->SendMessage(WM_INITIALUPDATE);
	}

	Attach(pView);
	return pView;
}

void CPaneHost::Layout()
{
	if(m_pAttached == NULL || m_pAttached->GetSafeHwnd() == NULL)
		return;

	CRect rc;
	GetClientRect(&rc);
	m_pAttached->SetWindowPos(NULL, 0, 0, rc.Width(), rc.Height(), SWP_NOZORDER | SWP_NOACTIVATE);
}

void CPaneHost::OnSize(UINT nType, int cx, int cy)
{
	CDockablePane::OnSize(nType, cx, cy);
	Layout();
}

//////////////////////////////////////////////////////////////////////////

BOOL CreatePaneToolBar(CMFCToolBar& toolBar, CWnd* pPane, UINT nIDResource)
{
	const DWORD dwStyle = WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_TOOLTIPS | CBRS_FLYBY;

	if(!toolBar.CreateEx(pPane, TBSTYLE_FLAT, dwStyle) || !toolBar.LoadToolBar(nIDResource, 0, 0, TRUE))
		return FALSE;

	toolBar.SetPaneStyle(toolBar.GetPaneStyle() & ~(CBRS_GRIPPER | CBRS_BORDER_ANY));
	toolBar.SetOwner(pPane);
	toolBar.SetRouteCommandsViaFrame(FALSE);
	return TRUE;
}

int LayoutPaneToolBar(CMFCToolBar& toolBar, int cx)
{
	if(toolBar.GetSafeHwnd() == NULL)
		return 0;

	CSize sz = toolBar.CalcFixedLayout(FALSE, TRUE);
	toolBar.SetWindowPos(NULL, 0, 0, cx, sz.cy, SWP_NOZORDER | SWP_NOACTIVATE);
	return sz.cy;
}
