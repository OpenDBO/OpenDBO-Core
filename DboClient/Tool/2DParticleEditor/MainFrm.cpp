// MainFrm.cpp : implementation of the CMainFrame class
//

#include "stdafx.h"
#include "2DParticleEditor.h"

#include "PathManager.h"
#include "UITheme.h"
#include "ToolVisualManager.h"

#include "MainFrm.h"

#ifdef _DEBUG
#define new DEBUG_NEW
#endif

#define THEME_SECTION           _T("Settings")
#define THEME_ENTRY             _T("Theme")

#define PANE_WIDTH              340
#define PANE_STYLE              (WS_CHILD | WS_VISIBLE | WS_CLIPSIBLINGS | WS_CLIPCHILDREN | CBRS_RIGHT | CBRS_FLOAT_MULTI)
#define PANE_CONTROL_STYLE      (AFX_CBRS_FLOAT | AFX_CBRS_CLOSE | AFX_CBRS_RESIZE | AFX_CBRS_AUTOHIDE)

// CMainFrame

IMPLEMENT_DYNCREATE(CMainFrame, CFrameWndEx)

BEGIN_MESSAGE_MAP(CMainFrame, CFrameWndEx)
	ON_WM_CREATE()
	ON_COMMAND_RANGE(ID_VIEW_THEME_DARK, ID_VIEW_THEME_LIGHT, &CMainFrame::OnViewTheme)
	ON_UPDATE_COMMAND_UI_RANGE(ID_VIEW_THEME_DARK, ID_VIEW_THEME_LIGHT, &CMainFrame::OnUpdateViewTheme)
END_MESSAGE_MAP()

static UINT indicators[] =
{
	ID_SEPARATOR,           // status line indicator
	ID_INDICATOR_CAPS,
	ID_INDICATOR_NUM,
	ID_INDICATOR_SCRL,
};

// CMainFrame construction/destruction

CMainFrame::CMainFrame()
: m_nThemeID(ID_VIEW_THEME_DARK)
{
	UINT nThemeID = AfxGetApp()->GetProfileInt(THEME_SECTION, THEME_ENTRY, ID_VIEW_THEME_DARK);
	if (nThemeID == ID_VIEW_THEME_DARK || nThemeID == ID_VIEW_THEME_LIGHT)
		m_nThemeID = nThemeID;
}

CMainFrame::~CMainFrame()
{
}


int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)
{
	if (CFrameWndEx::OnCreate(lpCreateStruct) == -1)
		return -1;

	// the look comes first, the bars and panes take their metrics from it
	ApplyTheme(m_nThemeID);

	if (!m_wndMenuBar.Create(this))
	{
		TRACE0("Failed to create menu bar\n");
		return -1;
	}
	m_wndMenuBar.SetPaneStyle((m_wndMenuBar.GetPaneStyle() & ~CBRS_GRIPPER) | CBRS_SIZE_DYNAMIC | CBRS_TOOLTIPS | CBRS_FLYBY);
	CMFCPopupMenu::SetForceMenuFocus(FALSE);

	if (!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC) ||
		!m_wndToolBar.LoadToolBar(IDR_MAINFRAME, 0, 0, TRUE))
	{
		TRACE0("Failed to create main toolbar\n");
		return -1;
	}
	m_wndToolBar.SetWindowText(_T("Standard"));

	if (!m_wndStatusBar.Create(this) ||
		!m_wndStatusBar.SetIndicators(indicators, sizeof(indicators)/sizeof(UINT)))
	{
		TRACE0("Failed to create status bar\n");
		return -1;
	}

	EnableDocking(CBRS_ALIGN_ANY);
	EnableAutoHidePanes(CBRS_ALIGN_ANY);

	m_wndMenuBar.EnableDocking(CBRS_ALIGN_ANY);
	m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY);
	DockPane(&m_wndMenuBar);
	DockPane(&m_wndToolBar);

	// dividers wide enough to grab
	CPaneDivider::m_nDefaultWidth = 6;

	if (!CreatePanes())
		return -1;

	DockPanes();

	return 0;
}

BOOL CMainFrame::CreatePanes()
{
	CString strCaption;

	strCaption.LoadString(IDR_PANE_ATTRIBUTE);
	if (!m_AttrPane.Create(strCaption, this, CRect(0, 0, PANE_WIDTH, 300), TRUE, IDR_PANE_ATTRIBUTE,
		PANE_STYLE, AFX_CBRS_REGULAR_TABS, PANE_CONTROL_STYLE))
		return FALSE;

	strCaption.LoadString(IDR_PANE_PROPERTIES);
	if (!m_PropertisPane.Create(strCaption, this, CRect(0, 0, PANE_WIDTH, 400), TRUE, IDR_PANE_PROPERTIES,
		PANE_STYLE, AFX_CBRS_REGULAR_TABS, PANE_CONTROL_STYLE))
		return FALSE;

	if (!m_wndPaneSystem.Create(this, IDR_PANE_SYSTEM, RUNTIME_CLASS(CSystemPane), CSize(PANE_WIDTH, 300), CBRS_RIGHT))
		return FALSE;

	if (!m_wndPaneInfomation.Create(this, IDR_PANE_INFOMATION, RUNTIME_CLASS(CInfomationPane), CSize(PANE_WIDTH, 150), CBRS_RIGHT))
		return FALSE;

	m_AttrPane.EnableDocking(CBRS_ALIGN_ANY);
	m_PropertisPane.EnableDocking(CBRS_ALIGN_ANY);
	m_wndPaneSystem.EnableDocking(CBRS_ALIGN_ANY);
	m_wndPaneInfomation.EnableDocking(CBRS_ALIGN_ANY);
	return TRUE;
}

void CMainFrame::DockPanes()
{
	// right: mouse information on top, the particles with the background as tabs, their properties under them
	CDockablePane* pTabs = NULL;
	DockPane(&m_AttrPane);
	m_wndPaneSystem.AttachToTabWnd(&m_AttrPane, DM_SHOW, FALSE, &pTabs);
	m_AttrPane.ShowPane(TRUE, FALSE, TRUE);

	m_PropertisPane.DockToWindow(pTabs, CBRS_ALIGN_BOTTOM);
	m_wndPaneInfomation.DockToWindow(pTabs, CBRS_ALIGN_TOP);

	RecalcLayout();
}

BOOL CMainFrame::PreCreateWindow(CREATESTRUCT& cs)
{
	if( !CFrameWndEx::PreCreateWindow(cs) )
		return FALSE;

	// the caption is the name of the tool only, the document has no name
	cs.style = WS_OVERLAPPED | WS_CAPTION
		 | WS_THICKFRAME | WS_MINIMIZEBOX | WS_MAXIMIZEBOX | WS_MAXIMIZE | WS_SYSMENU;

	cs.style |= WS_CLIPCHILDREN|WS_CLIPSIBLINGS;
	return TRUE;
}


// CMainFrame diagnostics

#ifdef _DEBUG
void CMainFrame::AssertValid() const
{
	CFrameWndEx::AssertValid();
}

void CMainFrame::Dump(CDumpContext& dc) const
{
	CFrameWndEx::Dump(dc);
}

#endif //_DEBUG


// CMainFrame message handlers

void CMainFrame::ApplyTheme(UINT nThemeID)
{
	m_nThemeID = (nThemeID == ID_VIEW_THEME_LIGHT) ? ID_VIEW_THEME_LIGHT : ID_VIEW_THEME_DARK;

	// the palette first: the visual manager takes its colors from it when it is made
	UITheme::SetDark(m_nThemeID == ID_VIEW_THEME_DARK);

	// plain tabs, drawn flat by the visual manager; set before it resets the tab groups
	CTabbedPane::m_StyleTabWnd = CMFCTabCtrl::STYLE_3D;
	CMFCVisualManager::SetDefaultManager(RUNTIME_CLASS(CToolVisualManager));

	// a new visual manager puts the docking back to the plain one
	CDockingManager::SetDockingMode(DT_SMART);

	// also themes the controls and redraws every window
	if (GetSafeHwnd())
		UITheme::ApplyToAllWindows();
}

void CMainFrame::OnViewTheme(UINT nID)
{
	CWaitCursor wait;
	ApplyTheme(nID);
	AfxGetApp()->WriteProfileInt(THEME_SECTION, THEME_ENTRY, m_nThemeID);
}

void CMainFrame::OnUpdateViewTheme(CCmdUI* pCmdUI)
{
	pCmdUI->SetRadio(pCmdUI->m_nID == m_nThemeID);
}
