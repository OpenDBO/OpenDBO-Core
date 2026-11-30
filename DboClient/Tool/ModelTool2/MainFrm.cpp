// MainFrm.cpp : implementation of the CMainFrame class
//

#include "stdafx.h"
#include "ModelTool2.h"
#include "ModelToolApplication.h"
#include "ClumpPane.h"
#include "MaterialPane.h"
#include "AnimSetPane.h"
#include "AttackTypePane.h"
#include "BoneEditPane.h"
#include "AnimPlayPane.h"
#include "PropertyPane.h"
#include "TreePCPane.h"
#include "TreeMob.h"
#include "TreeObjectPane.h"
#include "TreeItemPane.h"
#include "BBoxPane.h"
#include "EnvMapPane.h"
#include "DummyModelPane.h"
#include "LinkEffectPane.h"
#include "ItemViewPane.h"
#include "TreeNPCPane.h"
#include "TreeVehiclePane.h"
#include "NaviMeshPane.h"
#include "VehicleViewPane.h"

#include "MainFrm.h"
#include "UITheme.h"
#include "MTVisualManager.h"

#ifdef _DEBUG
#define new DEBUG_NEW
#endif

#define TOOLBAR_EDIT_WIDTH      50
#define TOOLBAR_FIND_WIDTH      180
#define TOOLBAR_FIND_IMAGE      11      ///< the magnifier, last image of the standard toolbar bitmap

// toolbar ids: AFX_IDW_TOOLBAR + 1 is the status bar, the user toolbars start at + 40 in mfc
#define IDW_TOOLBAR_TOON        (AFX_IDW_CONTROLBAR_FIRST + 40)
#define IDW_TOOLBAR_SKIN        (AFX_IDW_CONTROLBAR_FIRST + 41)

#define THEME_SECTION           _T("Settings")
#define THEME_ENTRY             _T("Theme")

// CMainFrame

IMPLEMENT_DYNCREATE(CMainFrame, CFrameWndEx)

BEGIN_MESSAGE_MAP(CMainFrame, CFrameWndEx)
	ON_WM_CREATE()
	ON_WM_CLOSE()
    ON_COMMAND(ID_PANE_ANIMATIONPLAY, &CMainFrame::OnPaneAnimationplay)
    ON_COMMAND(ID_PANE_ANIMATIONSET, &CMainFrame::OnPaneAnimationset)
    ON_UPDATE_COMMAND_UI(ID_PANE_ANIMATIONPLAY, &CMainFrame::OnUpdatePaneAnimationplay)
    ON_UPDATE_COMMAND_UI(ID_PANE_ANIMATIONSET, &CMainFrame::OnUpdatePaneAnimationset)
    ON_COMMAND(ID_PANE_ATTACKTYPE, &CMainFrame::OnPaneAttacktype)
    ON_UPDATE_COMMAND_UI(ID_PANE_ATTACKTYPE, &CMainFrame::OnUpdatePaneAttacktype)
    ON_COMMAND(ID_PANE_BBOXEDIT, &CMainFrame::OnPaneBboxedit)
    ON_UPDATE_COMMAND_UI(ID_PANE_BBOXEDIT, &CMainFrame::OnUpdatePaneBboxedit)
    ON_COMMAND(ID_PANE_BONEEDIT, &CMainFrame::OnPaneBoneedit)
    ON_UPDATE_COMMAND_UI(ID_PANE_BONEEDIT, &CMainFrame::OnUpdatePaneBoneedit)
    ON_COMMAND(ID_PANE_CLUMPEDIT, &CMainFrame::OnPaneClumpedit)
    ON_UPDATE_COMMAND_UI(ID_PANE_CLUMPEDIT, &CMainFrame::OnUpdatePaneClumpedit)
    ON_COMMAND(ID_PANE_EVENTPROPERTIES, &CMainFrame::OnPaneEventproperties)
    ON_UPDATE_COMMAND_UI(ID_PANE_EVENTPROPERTIES, &CMainFrame::OnUpdatePaneEventproperties)
    ON_COMMAND(ID_PANE_MATERIALEDIT, &CMainFrame::OnPaneMaterialedit)
    ON_UPDATE_COMMAND_UI(ID_PANE_MATERIALEDIT, &CMainFrame::OnUpdatePaneMaterialedit)
    ON_COMMAND(ID_PANE_PCTREE, &CMainFrame::OnPanePctree)
    ON_UPDATE_COMMAND_UI(ID_PANE_PCTREE, &CMainFrame::OnUpdatePanePctree)
    ON_COMMAND(ID_PANE_MOBTREE, &CMainFrame::OnPaneMobTree)
    ON_UPDATE_COMMAND_UI(ID_PANE_MOBTREE, &CMainFrame::OnUpdatePaneMobTree)
    ON_COMMAND(ID_PANE_OBJECTTREE, &CMainFrame::OnPaneObjecttree)
    ON_UPDATE_COMMAND_UI(ID_PANE_OBJECTTREE, &CMainFrame::OnUpdatePaneObjecttree)
    ON_COMMAND(ID_PANE_DUMMYMODEL, &CMainFrame::OnPaneDummymodel)
    ON_UPDATE_COMMAND_UI(ID_PANE_DUMMYMODEL, &CMainFrame::OnUpdatePaneDummymodel)
    ON_COMMAND(ID_TOOL_CAMERA_SENSE, &CMainFrame::OnCameraSense)
    ON_COMMAND(ID_TOOL_THICKNESS, &CMainFrame::OnToonThickness)
    ON_COMMAND(ID_TOOL_TOONCOLOR, &CMainFrame::OnToonColor)
    ON_COMMAND(ID_TOOLBAR_HEADSKINCOLOR, &CMainFrame::OnHeadSkinColor)
    ON_COMMAND(ID_TOOLBAR_BODYSKINCOLOR, &CMainFrame::OnBodySkinColor)
    ON_UPDATE_COMMAND_UI(ID_TOOL_CAMERA_SENSE, &CMainFrame::OnUpdateToolBarControl)
    ON_UPDATE_COMMAND_UI(ID_TOOL_THICKNESS, &CMainFrame::OnUpdateToolBarControl)
    ON_UPDATE_COMMAND_UI(ID_TOOL_TOONCOLOR, &CMainFrame::OnUpdateToolBarControl)
    ON_UPDATE_COMMAND_UI(ID_TOOLBAR_HEADSKINCOLOR, &CMainFrame::OnUpdateToolBarControl)
    ON_UPDATE_COMMAND_UI(ID_TOOLBAR_BODYSKINCOLOR, &CMainFrame::OnUpdateToolBarControl)
    ON_COMMAND(ID_PANE_ITEMTREEE, &CMainFrame::OnPaneItemtreee)
    ON_UPDATE_COMMAND_UI(ID_PANE_ITEMTREEE, &CMainFrame::OnUpdatePaneItemtreee)
    ON_COMMAND(ID_PANE_ENVIROMENTMAP, &CMainFrame::OnPaneEnviromentmap)
    ON_COMMAND(ID_PANE_ITEMVIEW, &CMainFrame::OnPaneItemview)
    ON_UPDATE_COMMAND_UI(ID_PANE_ITEMVIEW, &CMainFrame::OnUpdatePaneItemview)
    ON_COMMAND(ID_PANE_NPCTREE, &CMainFrame::OnPaneNpctree)
    ON_UPDATE_COMMAND_UI(ID_PANE_NPCTREE, &CMainFrame::OnUpdatePaneNpctree)
    ON_COMMAND(ID_PANE_VEHICLEVIEW, &CMainFrame::OnPaneVehicleview)
    ON_UPDATE_COMMAND_UI(ID_PANE_VEHICLEVIEW, &CMainFrame::OnUpdatePaneVehicleview)
    ON_COMMAND(ID_PANE_VEHICLETREE, &CMainFrame::OnPaneVehicletree)
    ON_UPDATE_COMMAND_UI(ID_PANE_VEHICLETREE, &CMainFrame::OnUpdatePaneVehicletree)
    ON_COMMAND(ID_VIEW_TOOLBAR_TOON, &CMainFrame::OnViewToolBarToon)
    ON_UPDATE_COMMAND_UI(ID_VIEW_TOOLBAR_TOON, &CMainFrame::OnUpdateViewToolBarToon)
    ON_COMMAND(ID_VIEW_TOOLBAR_SKIN, &CMainFrame::OnViewToolBarSkin)
    ON_UPDATE_COMMAND_UI(ID_VIEW_TOOLBAR_SKIN, &CMainFrame::OnUpdateViewToolBarSkin)
    ON_COMMAND(ID_TOOL_FIND, &CMainFrame::OnToolFind)
    ON_COMMAND(ID_TOOL_FIND_FOCUS, &CMainFrame::OnToolFindFocus)
    ON_UPDATE_COMMAND_UI(ID_TOOL_FIND, &CMainFrame::OnUpdateToolBarControl)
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

/// what each docking pane holds: its id (caption string too), view, size and starting side
struct SPaneInfo
{
    UINT            nID;
    CRuntimeClass*  pViewClass;
    int             nWidth;
    int             nHeight;
    DWORD           dwAlign;
};

static const SPaneInfo s_aPaneInfo[] =
{
    { IDR_PANE_ANIMPLAY,    RUNTIME_CLASS(CAnimPlayPane),     600,  72, CBRS_BOTTOM },
    { IDR_PANE_BONEEDIT,    RUNTIME_CLASS(CBoneEditPane),     360, 400, CBRS_RIGHT },
    { IDR_PANE_LINKEFFECT,  RUNTIME_CLASS(CLinkEffectPane),   360, 400, CBRS_RIGHT },
    { IDR_PANE_BBOX,        RUNTIME_CLASS(CBBoxPane),         360, 400, CBRS_RIGHT },
    { IDR_PANE_CLUMP,       RUNTIME_CLASS(CClumpPane),        300, 400, CBRS_LEFT },
    { IDR_PANE_MATERIAL,    RUNTIME_CLASS(CMaterialPane),     300, 400, CBRS_LEFT },
    { IDR_PANE_DUMMY,       RUNTIME_CLASS(CDummyModelPane),   300, 400, CBRS_LEFT },
    { IDR_PANE_ANIMSET,     RUNTIME_CLASS(CAnimSetPane),      360, 400, CBRS_RIGHT },
    { IDR_PANE_ATTACKTYPE,  RUNTIME_CLASS(CAttackTypePane),   360, 400, CBRS_RIGHT },
    { IDR_PANE_PROPERTIES,  RUNTIME_CLASS(CPropertyPane),     360, 400, CBRS_RIGHT },
    { IDR_PANE_ITEMVIEW,    RUNTIME_CLASS(CItemViewPane),     360, 400, CBRS_RIGHT },
    { IDR_PANE_VEHICLEVIEW, RUNTIME_CLASS(CVehicleViewPane),  360, 400, CBRS_RIGHT },
    { IDR_PANE_TREEPC,      RUNTIME_CLASS(CTreePCPane),       300, 400, CBRS_LEFT },
    { IDR_PANE_TREEMOB,     RUNTIME_CLASS(CTreeMobPane),      300, 400, CBRS_LEFT },
    { IDR_PANE_TREEOBJECT,  RUNTIME_CLASS(CTreeObjectPane),   300, 400, CBRS_LEFT },
    { IDR_PANE_TREENPC,     RUNTIME_CLASS(CTreeNPCPane),      300, 400, CBRS_LEFT },
    { IDR_PANE_TREEITEM,    RUNTIME_CLASS(CTreeItemPane),     300, 400, CBRS_LEFT },
    { IDR_PANE_TREEVEHICLE, RUNTIME_CLASS(CTreeVehiclePane),  300, 400, CBRS_LEFT },
    { IDR_PANE_ENVMAP,      RUNTIME_CLASS(CEnvMapPane),       300, 400, CBRS_LEFT },
    { IDR_PANE_NAVI,        RUNTIME_CLASS(CNaviMeshPane),     360, 400, CBRS_RIGHT },
};

static_assert(_countof(s_aPaneInfo) == 20, "one entry per CMainFrame::EPane");


// CMainFrame construction/destruction

CMainFrame::CMainFrame()
: m_clrToonColor(RGB(0, 0, 0))
, m_clrHeadSkinColor(RGB(255, 255, 255))
, m_clrBodySkinColor(RGB(255, 255, 255))
, m_nThemeID(ID_VIEW_THEME_DARK)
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

    // a menu bar instead of the window menu, so the menus follow the theme
    if (!m_wndMenuBar.Create(this))
    {
        TRACE0("Failed to create menu bar\n");
        return -1;
    }
    m_wndMenuBar.SetPaneStyle((m_wndMenuBar.GetPaneStyle() & ~CBRS_GRIPPER) | CBRS_SIZE_DYNAMIC | CBRS_TOOLTIPS | CBRS_FLYBY);
    CMFCPopupMenu::SetForceMenuFocus(FALSE);

	if (!m_wndStatusBar.Create(this) ||
		!m_wndStatusBar.SetIndicators(indicators,
		  sizeof(indicators)/sizeof(UINT)))
	{
		TRACE0("Failed to create status bar\n");
		return -1;      // fail to create
	}

    if (!CreateToolBars())
        return -1;

    EnableDocking(CBRS_ALIGN_ANY);
    // panes can be pinned to the frame sides, docking shows the drop markers
    EnableAutoHidePanes(CBRS_ALIGN_ANY);
    CDockingManager::SetDockingMode(DT_SMART);

    // menu on top, under it standard, toon and skin from the left
    m_wndMenuBar.EnableDocking(CBRS_ALIGN_ANY);
    DockPane(&m_wndMenuBar);
    DockPane(&m_wndToolBarSkin);
    DockPaneLeftOf(&m_wndToolBarToon, &m_wndToolBarSkin);
    DockPaneLeftOf(&m_wndToolBar, &m_wndToolBarToon);

    // dividers wide enough to grab
    CPaneDivider::m_nDefaultWidth = 6;

    if (!CreatePanes())
        return -1;

    DockPanes();

	return 0;
}

BOOL CMainFrame::CreateToolBars()
{
    const DWORD dwStyle = WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC;

    // locked: every toolbar keeps the image size of its own bitmap
    if (!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, dwStyle, CRect(1, 1, 1, 1), AFX_IDW_TOOLBAR) ||
        !m_wndToolBar.LoadToolBar(IDR_MAINFRAME, 0, 0, TRUE))
        return FALSE;

    if (!m_wndToolBarToon.CreateEx(this, TBSTYLE_FLAT, dwStyle, CRect(1, 1, 1, 1), IDW_TOOLBAR_TOON) ||
        !m_wndToolBarToon.LoadToolBar(IDR_TOOLBAR1, 0, 0, TRUE))
        return FALSE;

    if (!m_wndToolBarSkin.CreateEx(this, TBSTYLE_FLAT, dwStyle, CRect(1, 1, 1, 1), IDW_TOOLBAR_SKIN) ||
        !m_wndToolBarSkin.LoadToolBar(IDR_TOOLBAR2, 0, 0, TRUE))
        return FALSE;

    m_wndToolBar.SetWindowText(_T("Standard"));
    m_wndToolBarToon.SetWindowText(_T("Toon"));
    m_wndToolBarSkin.SetWindowText(_T("Skin"));

    // camera sensitivity and toon thickness are typed in the toolbar
    m_wndToolBarToon.ReplaceButton(ID_TOOL_CAMERA_SENSE, CMTToolBarEditBox(ID_TOOL_CAMERA_SENSE, -1, ES_AUTOHSCROLL, TOOLBAR_EDIT_WIDTH));
    m_wndToolBarToon.ReplaceButton(ID_TOOL_THICKNESS, CMTToolBarEditBox(ID_TOOL_THICKNESS, -1, ES_AUTOHSCROLL, TOOLBAR_EDIT_WIDTH));
    CMFCToolBarEditBoxButton::SetContentsAll(ID_TOOL_CAMERA_SENSE, _T("2.0"));
    CMFCToolBarEditBoxButton::SetContentsAll(ID_TOOL_THICKNESS, _T("1.0"));

    // the model search, at the end of the standard toolbar
    m_wndToolBar.InsertSeparator();
    m_wndToolBar.InsertButton(CMFCToolBarButton(ID_TOOL_FIND_FOCUS, TOOLBAR_FIND_IMAGE, NULL, FALSE, TRUE));
    m_wndToolBar.InsertButton(CMTToolBarEditBox(ID_TOOL_FIND, -1, ES_AUTOHSCROLL, TOOLBAR_FIND_WIDTH));

    // the color buttons keep the image of the toolbar bitmap, with the color under it
    struct SColorButton
    {
        CMFCToolBar*    pToolBar;
        UINT            nID;
        COLORREF        clr;
        BOOL            bMoreColors;
    };
    const SColorButton aColorButton[] =
    {
        { &m_wndToolBarToon, ID_TOOL_TOONCOLOR,         m_clrToonColor,     FALSE },
        { &m_wndToolBarSkin, ID_TOOLBAR_HEADSKINCOLOR,  m_clrHeadSkinColor, TRUE },
        { &m_wndToolBarSkin, ID_TOOLBAR_BODYSKINCOLOR,  m_clrBodySkinColor, TRUE },
    };
    for (int i = 0; i < _countof(aColorButton); ++i)
    {
        const SColorButton& info = aColorButton[i];

        int nIndex = info.pToolBar->CommandToIndex(info.nID);
        if (nIndex < 0)
            continue;

        CMFCColorMenuButton button(info.nID, NULL);
        button.SetImage(info.pToolBar->GetButton(nIndex)->GetImage());
        button.SetColor(info.clr, FALSE);
        if (info.bMoreColors)
            button.EnableOtherButton(_T("More Colors..."));

        info.pToolBar->ReplaceButton(info.nID, button);
    }

    m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY);
    m_wndToolBarToon.EnableDocking(CBRS_ALIGN_ANY);
    m_wndToolBarSkin.EnableDocking(CBRS_ALIGN_ANY);
    return TRUE;
}

BOOL CMainFrame::CreatePanes()
{
    for (int i = 0; i < PANE_COUNT; ++i)
    {
        const SPaneInfo& info = s_aPaneInfo[i];
        if (!m_aPane[i].Create(this, info.nID, info.pViewClass, CSize(info.nWidth, info.nHeight), info.dwAlign))
        {
            TRACE1("Failed to create docking pane %u\n", info.nID);
            return FALSE;
        }

        m_aPane[i].EnableDocking(CBRS_ALIGN_ANY);
    }

    return TRUE;
}

void CMainFrame::DockPanes()
{
    // the sides take the whole height, the playback bar sits between them under the view

    // left: the model lists as tabs, under them clump, material, dummy and env map as tabs
    CDockablePane* pTreeTabs = NULL;
    DockPane(&m_aPane[PANE_TREEPC]);
    m_aPane[PANE_TREEMOB].AttachToTabWnd(&m_aPane[PANE_TREEPC], DM_SHOW, FALSE, &pTreeTabs);
    m_aPane[PANE_TREEOBJECT].AttachToTabWnd(pTreeTabs, DM_SHOW, FALSE);
    m_aPane[PANE_TREENPC].AttachToTabWnd(pTreeTabs, DM_SHOW, FALSE);
    m_aPane[PANE_TREEITEM].AttachToTabWnd(pTreeTabs, DM_SHOW, FALSE);
    m_aPane[PANE_TREEVEHICLE].AttachToTabWnd(pTreeTabs, DM_SHOW, FALSE);
    m_aPane[PANE_TREEPC].ShowPane(TRUE, FALSE, TRUE);

    CDockablePane* pClumpTabs = NULL;
    m_aPane[PANE_CLUMP].DockToWindow(pTreeTabs, CBRS_ALIGN_BOTTOM);
    m_aPane[PANE_MATERIAL].AttachToTabWnd(&m_aPane[PANE_CLUMP], DM_SHOW, FALSE, &pClumpTabs);
    m_aPane[PANE_DUMMY].AttachToTabWnd(pClumpTabs, DM_SHOW, FALSE);
    m_aPane[PANE_ENVMAP].AttachToTabWnd(pClumpTabs, DM_SHOW, FALSE);
    m_aPane[PANE_CLUMP].ShowPane(TRUE, FALSE, TRUE);

    // right: animations (item and vehicle views with them), under them the event properties,
    // attack type, bones (navi mesh for objects), link effects and bbox as tabs
    CDockablePane* pAnimSetTabs = NULL;
    DockPane(&m_aPane[PANE_ANIMSET]);
    m_aPane[PANE_ITEMVIEW].AttachToTabWnd(&m_aPane[PANE_ANIMSET], DM_SHOW, FALSE, &pAnimSetTabs);
    m_aPane[PANE_VEHICLEVIEW].AttachToTabWnd(pAnimSetTabs, DM_SHOW, FALSE);
    m_aPane[PANE_ANIMSET].ShowPane(TRUE, FALSE, TRUE);

    CDockablePane* pPropertyTabs = NULL;
    m_aPane[PANE_PROPERTIES].DockToWindow(pAnimSetTabs, CBRS_ALIGN_BOTTOM);
    m_aPane[PANE_ATTACKTYPE].AttachToTabWnd(&m_aPane[PANE_PROPERTIES], DM_SHOW, FALSE, &pPropertyTabs);
    m_aPane[PANE_BONEEDIT].AttachToTabWnd(pPropertyTabs, DM_SHOW, FALSE);
    m_aPane[PANE_NAVI].AttachToTabWnd(pPropertyTabs, DM_SHOW, FALSE);
    m_aPane[PANE_LINKEFFECT].AttachToTabWnd(pPropertyTabs, DM_SHOW, FALSE);
    m_aPane[PANE_BBOX].AttachToTabWnd(pPropertyTabs, DM_SHOW, FALSE);
    m_aPane[PANE_PROPERTIES].ShowPane(TRUE, FALSE, TRUE);

    // bottom: the animation playback bar
    DockPane(&m_aPane[PANE_ANIMPLAY]);

    // closed until opened from the menu or toolbar, as before
    m_aPane[PANE_ENVMAP].ShowPane(FALSE, FALSE, FALSE);
    m_aPane[PANE_ITEMVIEW].ShowPane(FALSE, FALSE, FALSE);
    m_aPane[PANE_VEHICLEVIEW].ShowPane(FALSE, FALSE, FALSE);
    SetVisibleNaviPane(FALSE);

    RecalcLayout();
}

CViewDockPane* CMainFrame::FindPane(UINT nPaneID)
{
    for (int i = 0; i < PANE_COUNT; ++i)
    {
        if (s_aPaneInfo[i].nID == nPaneID)
            return &m_aPane[i];
    }

    return NULL;
}

void CMainFrame::ShowViewPane(UINT nPaneID, BOOL bShow)
{
    CViewDockPane* pPane = FindPane(nPaneID);
    if (pPane && pPane->GetSafeHwnd())
        pPane->ShowPane(bShow, FALSE, bShow);
}

void CMainFrame::UpdateViewPaneCheck(UINT nPaneID, CCmdUI* pCmdUI)
{
    CViewDockPane* pPane = FindPane(nPaneID);
    pCmdUI->SetCheck(pPane && pPane->GetSafeHwnd() && pPane->IsVisible());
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

BOOL CMainFrame::OnCmdMsg(UINT nID, int nCode, void* pExtra, AFX_CMDHANDLERINFO* pHandlerInfo)
{
    if (CFrameWndEx::OnCmdMsg(nID, nCode, pExtra, pHandlerInfo))
        return TRUE;

    // the panes are views without a document, the document still gets the commands while one of them is active
    CView* pView = DYNAMIC_DOWNCAST(CView, GetDlgItem(AFX_IDW_PANE_FIRST));
    if (pView && pView != GetActiveView() && pView->GetDocument())
        return pView->GetDocument()->OnCmdMsg(nID, nCode, pExtra, pHandlerInfo);

    return FALSE;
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

void CMainFrame::OnClose()
{

    // 종료시 저장할것인지 확인한다.
    GetSafeInstance(CTreePCPane)->OnShowSaveForChanges();
    GetSafeInstance(CTreeItemPane)->OnShowSaveForChanges();
    GetSafeInstance(CTreeObjectPane)->OnShowSaveForChanges();

	CFrameWndEx::OnClose();
}

void CMainFrame::OnPaneAnimationplay()
{
    ShowViewPane(IDR_PANE_ANIMPLAY, TRUE);
}

void CMainFrame::OnUpdatePaneAnimationplay(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_ANIMPLAY, pCmdUI);
}

void CMainFrame::OnPaneAnimationset()
{
    ShowViewPane(IDR_PANE_ANIMSET, TRUE);
}

void CMainFrame::OnUpdatePaneAnimationset(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_ANIMSET, pCmdUI);
}

void CMainFrame::OnPaneAttacktype()
{
    ShowViewPane(IDR_PANE_ATTACKTYPE, TRUE);
}

void CMainFrame::OnUpdatePaneAttacktype(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_ATTACKTYPE, pCmdUI);
}

void CMainFrame::OnPaneBboxedit()
{
    ShowViewPane(IDR_PANE_BBOX, TRUE);
}

void CMainFrame::OnUpdatePaneBboxedit(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_BBOX, pCmdUI);
}

void CMainFrame::OnPaneBoneedit()
{
    ShowViewPane(IDR_PANE_BONEEDIT, TRUE);
}

void CMainFrame::OnUpdatePaneBoneedit(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_BONEEDIT, pCmdUI);
}

void CMainFrame::OnPaneClumpedit()
{
    ShowViewPane(IDR_PANE_CLUMP, TRUE);
}

void CMainFrame::OnUpdatePaneClumpedit(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_CLUMP, pCmdUI);
}

void CMainFrame::OnPaneEventproperties()
{
    ShowViewPane(IDR_PANE_PROPERTIES, TRUE);
}

void CMainFrame::OnUpdatePaneEventproperties(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_PROPERTIES, pCmdUI);
}

void CMainFrame::OnPaneMaterialedit()
{
    ShowViewPane(IDR_PANE_MATERIAL, TRUE);
}

void CMainFrame::OnUpdatePaneMaterialedit(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_MATERIAL, pCmdUI);
}

void CMainFrame::OnPanePctree()
{
    ShowViewPane(IDR_PANE_TREEPC, TRUE);
}

void CMainFrame::OnUpdatePanePctree(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_TREEPC, pCmdUI);
}

void CMainFrame::OnPaneMobTree()
{
    ShowViewPane(IDR_PANE_TREEMOB, TRUE);
}

void CMainFrame::OnUpdatePaneMobTree(CCmdUI* pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_TREEMOB, pCmdUI);
}

void CMainFrame::OnPaneObjecttree()
{
    ShowViewPane(IDR_PANE_TREEOBJECT, TRUE);
}

void CMainFrame::OnUpdatePaneObjecttree(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_TREEOBJECT, pCmdUI);
}

void CMainFrame::OnPaneDummymodel()
{
    ShowViewPane(IDR_PANE_DUMMY, TRUE);
}

void CMainFrame::OnUpdatePaneDummymodel(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_DUMMY, pCmdUI);
}

void CMainFrame::OnPaneItemtreee()
{
    ShowViewPane(IDR_PANE_TREEITEM, TRUE);
}

void CMainFrame::OnUpdatePaneItemtreee(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_TREEITEM, pCmdUI);
}

void CMainFrame::OnPaneEnviromentmap()
{
    ShowViewPane(IDR_PANE_ENVMAP, TRUE);
}

void CMainFrame::OnPaneItemview()
{
    CViewDockPane* pPane = FindPane(IDR_PANE_ITEMVIEW);
    ShowViewPane(IDR_PANE_ITEMVIEW, !pPane->IsVisible());
}

void CMainFrame::OnUpdatePaneItemview(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_ITEMVIEW, pCmdUI);
}

void CMainFrame::OnPaneVehicleview()
{
    CViewDockPane* pPane = FindPane(IDR_PANE_VEHICLEVIEW);
    ShowViewPane(IDR_PANE_VEHICLEVIEW, !pPane->IsVisible());
}

void CMainFrame::OnUpdatePaneVehicleview(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_VEHICLEVIEW, pCmdUI);
}

void CMainFrame::OnPaneNpctree()
{
    ShowViewPane(IDR_PANE_TREENPC, TRUE);
}

void CMainFrame::OnUpdatePaneNpctree(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_TREENPC, pCmdUI);
}

void CMainFrame::OnPaneVehicletree()
{
    ShowViewPane(IDR_PANE_TREEVEHICLE, TRUE);
}

void CMainFrame::OnUpdatePaneVehicletree(CCmdUI *pCmdUI)
{
    UpdateViewPaneCheck(IDR_PANE_TREEVEHICLE, pCmdUI);
}

void CMainFrame::ToggleToolBar(CMFCToolBar& toolBar)
{
    ShowPane(&toolBar, !toolBar.IsVisible(), FALSE, FALSE);
    RecalcLayout();
}

void CMainFrame::OnViewToolBarToon()
{
    ToggleToolBar(m_wndToolBarToon);
}

void CMainFrame::OnUpdateViewToolBarToon(CCmdUI *pCmdUI)
{
    pCmdUI->SetCheck(m_wndToolBarToon.IsVisible());
}

void CMainFrame::OnViewToolBarSkin()
{
    ToggleToolBar(m_wndToolBarSkin);
}

void CMainFrame::OnUpdateViewToolBarSkin(CCmdUI *pCmdUI)
{
    pCmdUI->SetCheck(m_wndToolBarSkin.IsVisible());
}

void CMainFrame::ApplyTheme(UINT nThemeID)
{
    m_nThemeID = (nThemeID == ID_VIEW_THEME_LIGHT) ? ID_VIEW_THEME_LIGHT : ID_VIEW_THEME_DARK;

    // the palette first: the visual manager takes its colors from it when it is made
    UITheme::SetDark(m_nThemeID == ID_VIEW_THEME_DARK);

    // plain tabs, drawn flat by the visual manager; set before it resets the tab groups
    CTabbedPane::m_StyleTabWnd = CMFCTabCtrl::STYLE_3D;
    CMFCVisualManager::SetDefaultManager(RUNTIME_CLASS(CMTVisualManager));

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

void CMainFrame::OnUpdateViewTheme(CCmdUI *pCmdUI)
{
    pCmdUI->SetRadio(pCmdUI->m_nID == m_nThemeID);
}

void CMainFrame::OnUpdateToolBarControl(CCmdUI *pCmdUI)
{
    pCmdUI->Enable(TRUE);
}

void CMainFrame::OnCameraSense()
{
    if(!CModelToolApplication::GetInstance())
        return;

    // sent at every key typed, only a complete positive value is applied
    RwReal fCameraSense = (RwReal)atof(CMFCToolBarEditBoxButton::GetContentsAll(ID_TOOL_CAMERA_SENSE));
    if(fCameraSense <= 0.0f)
        return;

    CNtlGameCamera* pCamera = (CNtlGameCamera*)CModelToolApplication::GetInstance()->GetCamera();
    if(pCamera)
        pCamera->SetRatioDistance(fCameraSense);
}

void CMainFrame::OnToonThickness()
{
    ApplyToonInk();
}

void CMainFrame::OnToonColor()
{
    m_clrToonColor = CMFCColorMenuButton::GetColorByCmdID(ID_TOOL_TOONCOLOR);
    ApplyToonInk();
}

void CMainFrame::ApplyToonInk()
{
    if(!CModelToolApplication::GetInstance())
        return;

    // sent at every key typed: only a complete positive thickness is applied
    CString strThickness = CMFCToolBarEditBoxButton::GetContentsAll(ID_TOOL_THICKNESS);
    strThickness.Trim();
    RwReal fThickness = (RwReal)atof(strThickness);
    if(fThickness <= 0.0f)
        return;

    RwRGBA color = {GetRValue(m_clrToonColor), GetGValue(m_clrToonColor), GetBValue(m_clrToonColor), 255};
    CModelToolApplication::GetInstance()->SetToonInk(fThickness, color);
}

void CMainFrame::FocusToolBarEdit(UINT nID)
{
    CMFCToolBarEditBoxButton* pEdit = CMFCToolBarEditBoxButton::GetByCmd(nID);
    if (pEdit && pEdit->GetEditBox())
    {
        pEdit->GetEditBox()->SetFocus();
        pEdit->GetEditBox()->SetSel(0, -1);
    }
}

void CMainFrame::OnHeadSkinColor()
{
    m_clrHeadSkinColor = CMFCColorMenuButton::GetColorByCmdID(ID_TOOLBAR_HEADSKINCOLOR);
    ApplyHeadSkinColor();
}

void CMainFrame::OnBodySkinColor()
{
    m_clrBodySkinColor = CMFCColorMenuButton::GetColorByCmdID(ID_TOOLBAR_BODYSKINCOLOR);
    ApplyBodySkinColor();
}

void CMainFrame::ApplyHeadSkinColor()
{
    if(CModelToolApplication::GetInstance() && CModelToolApplication::GetInstance()->GetEditChar())
    {
        CModelToolApplication::GetInstance()->GetEditChar()->SetHeadColor(GetRValue(m_clrHeadSkinColor),
                                                                           GetGValue(m_clrHeadSkinColor),
                                                                           GetBValue(m_clrHeadSkinColor));
    }
}

void CMainFrame::ApplyBodySkinColor()
{
    if(CModelToolApplication::GetInstance() && CModelToolApplication::GetInstance()->GetEditChar())
    {
        CModelToolApplication::GetInstance()->GetEditChar()->SetSkinColor(GetRValue(m_clrBodySkinColor),
                                                                           GetGValue(m_clrBodySkinColor),
                                                                           GetBValue(m_clrBodySkinColor));
    }
}

/// the next item of the tree, in the order it shows them expanded
static HTREEITEM NextTreeItem(CTreeCtrl& tree, HTREEITEM hItem)
{
    if (hItem == NULL)
        return tree.GetRootItem();

    HTREEITEM hChild = tree.GetChildItem(hItem);
    if (hChild)
        return hChild;

    while (hItem)
    {
        HTREEITEM hNext = tree.GetNextSiblingItem(hItem);
        if (hNext)
            return hNext;
        hItem = tree.GetParentItem(hItem);
    }

    return NULL;
}

/// the first model after hAfter whose name holds the text, once round the tree
static HTREEITEM FindTreeItem(CTreeCtrl& tree, CString strText, HTREEITEM hAfter)
{
    strText.MakeUpper();

    HTREEITEM hItem = hAfter;
    const UINT nCount = tree.GetCount();
    for (UINT i = 0; i <= nCount; ++i)
    {
        hItem = NextTreeItem(tree, hItem);
        if (hItem == NULL)
            hItem = tree.GetRootItem();
        if (hItem == NULL)
            return NULL;

        // the models, not their folders
        if (tree.ItemHasChildren(hItem) || tree.GetParentItem(hItem) == NULL)
            continue;

        CString strName = tree.GetItemText(hItem);
        strName.MakeUpper();
        if (strName.Find(strText) >= 0)
            return hItem;
    }

    return NULL;
}

CTreeCtrl* CMainFrame::GetOpenModelTree(CView** ppView)
{
    const UINT aTree[] = { IDR_PANE_TREEPC, IDR_PANE_TREEMOB, IDR_PANE_TREENPC, IDR_PANE_TREEVEHICLE, IDR_PANE_TREEITEM, IDR_PANE_TREEOBJECT };
    for (int i = 0; i < _countof(aTree); ++i)
    {
        // the tab on top of its group
        CViewDockPane* pPane = FindPane(aTree[i]);
        CView* pView = pPane ? pPane->GetView() : NULL;
        if (pView == NULL || !pView->IsWindowVisible())
            continue;

        CTreeCtrl* pTree = NULL;
        if (CTreePCPane* pCharacterTree = DYNAMIC_DOWNCAST(CTreePCPane, pView))
            pTree = &pCharacterTree->GetTreeCtrl();
        else if (CTreeItemPane* pItemTree = DYNAMIC_DOWNCAST(CTreeItemPane, pView))
            pTree = &pItemTree->GetScriptTree();
        else if (CTreeObjectPane* pObjectTree = DYNAMIC_DOWNCAST(CTreeObjectPane, pView))
            pTree = &pObjectTree->GetScriptTree();

        if (pTree)
        {
            if (ppView)
                *ppView = pView;
            return pTree;
        }
    }

    return NULL;
}

void CMainFrame::FindModel(BOOL bOpen)
{
    CView* pView = NULL;
    CTreeCtrl* pTree = GetOpenModelTree(&pView);
    if (pTree == NULL)
        return;

    CString strText = CMFCToolBarEditBoxButton::GetContentsAll(ID_TOOL_FIND);
    strText.Trim();
    if (strText.IsEmpty())
    {
        pTree->SelectDropTarget(NULL);
        return;
    }

    HTREEITEM hFound = NULL;
    if (bOpen)
    {
        // the one found while typing, then the next ones after the open model
        hFound = pTree->GetDropHilightItem();
        if (hFound == NULL)
            hFound = FindTreeItem(*pTree, strText, pTree->GetSelectedItem());
    }
    else
    {
        hFound = FindTreeItem(*pTree, strText, NULL);
    }

    if (hFound == NULL)
    {
        pTree->SelectDropTarget(NULL);
        MessageBeep(MB_OK);
        return;
    }

    pTree->EnsureVisible(hFound);
    if (!bOpen)
    {
        pTree->SelectDropTarget(hFound);
        return;
    }

    pTree->SelectDropTarget(NULL);

    // the pane sets the mode of the tool (character, item, object) when it gets the focus
    CMFCToolBarEditBoxButton* pFind = CMFCToolBarEditBoxButton::GetByCmd(ID_TOOL_FIND);
    pView->SetFocus();
    pTree->SelectItem(hFound);
    if (pFind && pFind->GetEditBox())
        pFind->GetEditBox()->SetFocus();
}

void CMainFrame::OnToolFindFocus()
{
    FocusToolBarEdit(ID_TOOL_FIND);
}

void CMainFrame::OnToolFind()
{
    // every key typed: the first match is shown, it opens with Enter
    FindModel(FALSE);
}

BOOL CMainFrame::PreTranslateMessage(MSG* pMsg)
{
    if (pMsg->message == WM_KEYDOWN && (pMsg->wParam == VK_RETURN || pMsg->wParam == VK_ESCAPE))
    {
        CMFCToolBarEditBoxButton* pFind = CMFCToolBarEditBoxButton::GetByCmd(ID_TOOL_FIND);
        if (pFind && pFind->GetEditBox() && pMsg->hwnd == pFind->GetEditBox()->GetSafeHwnd())
        {
            if (pMsg->wParam == VK_RETURN)
            {
                FindModel(TRUE);
            }
            else
            {
                pFind->GetEditBox()->SetWindowText(_T(""));
                CTreeCtrl* pTree = GetOpenModelTree(NULL);
                if (pTree)
                    pTree->SelectDropTarget(NULL);
            }
            return TRUE;
        }
    }

    return CFrameWndEx::PreTranslateMessage(pMsg);
}

void CMainFrame::FillTreesFromData()
{

    const UINT aCharacterTree[] = { IDR_PANE_TREEPC, IDR_PANE_TREEMOB, IDR_PANE_TREENPC, IDR_PANE_TREEVEHICLE };
    for (int i = 0; i < _countof(aCharacterTree); ++i)
    {
        CViewDockPane* pPane = FindPane(aCharacterTree[i]);
        CTreePCPane* pTree = pPane ? DYNAMIC_DOWNCAST(CTreePCPane, pPane->GetView()) : NULL;
        if (pTree)
            pTree->FillFromData();
    }

    CViewDockPane* pPane = FindPane(IDR_PANE_TREEITEM);
    CTreeItemPane* pItemTree = pPane ? DYNAMIC_DOWNCAST(CTreeItemPane, pPane->GetView()) : NULL;
    if (pItemTree)
        pItemTree->FillFromData();

    pPane = FindPane(IDR_PANE_TREEOBJECT);
    CTreeObjectPane* pObjectTree = pPane ? DYNAMIC_DOWNCAST(CTreeObjectPane, pPane->GetView()) : NULL;
    if (pObjectTree)
        pObjectTree->FillFromData();
}

void CMainFrame::SetVisibleNaviPane( BOOL bVisible )
{
    ShowViewPane(IDR_PANE_NAVI, bVisible);
    ShowViewPane(IDR_PANE_BONEEDIT, !bVisible);
}
