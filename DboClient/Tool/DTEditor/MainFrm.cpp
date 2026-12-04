// MainFrm.cpp : implementation of the CMainFrame class
//

#include "stdafx.h"
#include "MainFrm.h"

// simulation
#include "precomp_ntlsimulation.h"
#include "NtlDTProp.h"
#include "NtlDTCinematicManager.h"
#include "NtlCameraController.h"
#include "NtlCameraManager.h"
#include "NtlSLEventFunc.h"
#include "NtlSLApi.h"
#include "NtlSLPacketGenerator.h"
#include "NtlSLCENode.h"

// DTEdit
#include "DTEditor.h"
#include "DTEditorDoc.h"
#include "DTEditorGlobal.h"

#include "ViewControlDlg.h"
#include "DirectionPane.h"
#include "DirectionPropController.h"
#include "DirectionPropEffect.h"
#include "DirectionPropSound.h"
#include "DirectionPropRefreeView.h"
#include "SoundOption.h"

// ToolUI
#include "UITheme.h"
#include "ToolVisualManager.h"

#ifdef _DEBUG
#define new DEBUG_NEW
#endif

#define THEME_SECTION           _T("Settings")
#define THEME_ENTRY             _T("Theme")


// CMainFrame

IMPLEMENT_DYNCREATE(CMainFrame, CFrameWndEx)

BEGIN_MESSAGE_MAP(CMainFrame, CFrameWndEx)
	ON_WM_CREATE()
	ON_WM_DESTROY()
	ON_COMMAND(ID_EDIT_MODE_COMBO, OnSelchangeEditMode)
	ON_COMMAND_RANGE(ID_VIEW_THEME_DARK, ID_VIEW_THEME_LIGHT, &CMainFrame::OnViewTheme)
	ON_UPDATE_COMMAND_UI_RANGE(ID_VIEW_THEME_DARK, ID_VIEW_THEME_LIGHT, &CMainFrame::OnUpdateViewTheme)

	ON_COMMAND(ID_SPLINEMARK_CONTROLLINE, &CMainFrame::OnSplinemarkControlline)
	ON_COMMAND(ID_SPLINEMARK_CURVELINE, &CMainFrame::OnSplinemarkCurveline)
	ON_COMMAND(ID_SPLINEMARK_CURVEROTATELINE, &CMainFrame::OnSplinemarkCurverotateline)
	ON_UPDATE_COMMAND_UI(ID_SPLINEMARK_CONTROLLINE, &CMainFrame::OnUpdateSplinemarkControlline)
	ON_UPDATE_COMMAND_UI(ID_SPLINEMARK_CURVELINE, &CMainFrame::OnUpdateSplinemarkCurveline)
	ON_UPDATE_COMMAND_UI(ID_SPLINEMARK_CURVEROTATELINE, &CMainFrame::OnUpdateSplinemarkCurverotateline)
	ON_COMMAND(ID_RENDERVIEW_WORLDRENDER_ONOFF, &CMainFrame::OnRenderviewWorldrenderOnoff)
	ON_UPDATE_COMMAND_UI(ID_RENDERVIEW_WORLDRENDER_ONOFF, &CMainFrame::OnUpdateRenderviewWorldrenderOnoff)
	ON_COMMAND(ID_WORLD_CHANGE, &CMainFrame::OnWorldChange)
	ON_COMMAND(ID_AVATAR_RACE, &CMainFrame::OnAvatrRaceClassGender)
	ON_COMMAND(ID_AVATAR_TELEPORT, &CMainFrame::OnAvatarTeleport)
	ON_COMMAND(ID_AVATAR_SPEED, &CMainFrame::OnAvatarSpeed)
	ON_COMMAND(ID_OPTION_SOUND, &CMainFrame::OnOptionSound)
	ON_COMMAND(ID_SPLINEMARK_CURVE_CUSTOMDATA_VISIBLE, &CMainFrame::OnSplinemarkCurveCustomdataVisible)
	ON_UPDATE_COMMAND_UI(ID_SPLINEMARK_CURVE_CUSTOMDATA_VISIBLE, &CMainFrame::OnUpdateSplinemarkCurveCustomdataVisible)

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
:m_nThemeID(ID_VIEW_THEME_DARK)
,m_pDirectionPane(NULL)
,m_pDirectionController(NULL)
,m_pDirectionPropEffect(NULL)
,m_pDirectionPropSound(NULL)
,m_pDirectionPropRefree(NULL)
{
	UINT nThemeID = AfxGetApp()->GetProfileInt(THEME_SECTION, THEME_ENTRY, ID_VIEW_THEME_DARK);
	if (nThemeID == ID_VIEW_THEME_DARK || nThemeID == ID_VIEW_THEME_LIGHT)
		m_nThemeID = nThemeID;
}

CMainFrame::~CMainFrame()
{
	NTL_DELETE(m_pDirectionPane);
	NTL_DELETE(m_pDirectionController);
	NTL_DELETE(m_pDirectionPropEffect);
	NTL_DELETE(m_pDirectionPropSound);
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
		TRACE0("Failed to create toolbar\n");
		return -1;
	}
	m_wndToolBar.SetWindowText(_T("Standard"));

	// the edit mode toolbar: the camera mode combo
	if (!m_wndEditMode.CreateEx(this, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC) ||
		!m_wndEditMode.LoadToolBar(IDR_EDIT_MODE_TOOLBAR, 0, 0, TRUE))
	{
		TRACE0("Failed to create edit mode toolbar\n");
		return -1;
	}
	m_wndEditMode.SetWindowText(_T("EditMode Bar"));

	CMFCToolBarComboBoxButton comboEditMode(ID_EDIT_MODE_COMBO, -1, CBS_DROPDOWNLIST, 150);
	comboEditMode.AddItem(_T("Third Camera"), (DWORD_PTR)EDIT_MODE_THIRD_CAMERA);
	comboEditMode.AddItem(_T("Free Camera"), (DWORD_PTR)EDIT_MODE_FREE_CAMERA);
	comboEditMode.SelectItem(0);
	m_wndEditMode.ReplaceButton(ID_EDIT_MODE_COMBO, comboEditMode);

	if (!m_wndStatusBar.Create(this) ||
		!m_wndStatusBar.SetIndicators(indicators, sizeof(indicators)/sizeof(UINT)))
	{
		TRACE0("Failed to create status bar\n");
		return -1;      // fail to create
	}

	EnableDocking(CBRS_ALIGN_ANY);
	EnableAutoHidePanes(CBRS_ALIGN_ANY);

	m_wndMenuBar.EnableDocking(CBRS_ALIGN_ANY);
	m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY);
	m_wndEditMode.EnableDocking(CBRS_ALIGN_ANY);
	DockPane(&m_wndMenuBar);
	DockPane(&m_wndToolBar);
	DockPaneLeftOf(&m_wndEditMode, &m_wndToolBar);

	// dividers wide enough to grab
	CPaneDivider::m_nDefaultWidth = 6;

	if (!CreatePanes())
		return -1;

	DockPanes();

	// 연출 관련 클래스
	m_pDirectionPane					= NTL_NEW CDirectionPane;
	m_pDirectionController				= NTL_NEW CDirectionPropController;
	m_pDirectionPropEffect				= NTL_NEW CDirectionPropEffect;
	m_pDirectionPropSound				= NTL_NEW CDirectionPropSound;

	// the panes are windows of their own, shown inside the docking panes
	const DWORD dwPaneStyle = WS_CHILD|WS_CLIPCHILDREN|WS_CLIPSIBLINGS;

	if (!m_ObjectPane.Create(_T("STATIC"), NULL, dwPaneStyle, CRect(0, 0, 0, 0), &m_hostSpline, 0))
		return -1;
	m_hostSpline.Attach(&m_ObjectPane);

	if (!m_PropertyPane.Create(_T("STATIC"), NULL, dwPaneStyle, CRect(0, 0, 0, 0), &m_hostProperties, 0))
		return -1;
	m_hostProperties.Attach(&m_PropertyPane);

	if (!m_SkillPane.Create(_T("STATIC"), NULL, dwPaneStyle, CRect(0, 0, 0, 0), &m_hostSkill, 0))
		return -1;
	m_hostSkill.Attach(&m_SkillPane);

	if (!m_BotPane.Create(_T("STATIC"), NULL, dwPaneStyle, CRect(0, 0, 0, 0), &m_hostBot, 0))
		return -1;
	m_hostBot.Attach(&m_BotPane);

	if (!m_pDirectionPane->Create(_T("STATIC"), NULL, dwPaneStyle, CRect(0, 0, 0, 0), &m_hostDirection, 0))
		return -1;
	m_hostDirection.Attach(m_pDirectionPane);

	if (!m_ScriptPane.Create(_T("STATIC"), NULL, dwPaneStyle, CRect(0, 0, 0, 0), &m_hostScript, 0))
		return -1;
	m_hostScript.Attach(&m_ScriptPane);

	if (!m_ControlPane.Create(IDD_CONTROL_PANE, &m_hostControl))
		return -1;
	m_hostControl.Attach(&m_ControlPane);

	UITheme::ApplyToAllWindows();

	return 0;
}

void CMainFrame::OnApplicationCreated()
{
	// the frame may be gone already: closed while the application was asking for the world
	if(!GetSafeHwnd())
		return;

	m_SkillPane.InitSkill();
	m_BotPane.InitBot();
	m_ScriptPane.LinkLuaErrorHandler();
}

BOOL CMainFrame::CreatePanes()
{
	if (!m_hostControl.Create(this, IDR_PANE_CONTROL, CSize(300, 200), CBRS_BOTTOM))
		return FALSE;
	if (!m_hostScript.Create(this, IDR_PANE_SCRIPT, CSize(300, 200), CBRS_BOTTOM))
		return FALSE;
	if (!m_hostSpline.Create(this, IDR_PANE_OPTIONS, CSize(300, 300), CBRS_RIGHT))
		return FALSE;
	if (!m_hostSkill.Create(this, IDR_PANE_SKILL, CSize(300, 300), CBRS_RIGHT))
		return FALSE;
	if (!m_hostBot.Create(this, IDR_PANE_BOT, CSize(300, 300), CBRS_RIGHT))
		return FALSE;
	if (!m_hostDirection.Create(this, IDR_DIRECTION_PANE, CSize(300, 300), CBRS_RIGHT))
		return FALSE;
	if (!m_hostProperties.Create(this, IDR_PANE_PROPERTIES, CSize(300, 300), CBRS_RIGHT))
		return FALSE;

	m_hostControl.EnableDocking(CBRS_ALIGN_ANY);
	m_hostScript.EnableDocking(CBRS_ALIGN_ANY);
	m_hostSpline.EnableDocking(CBRS_ALIGN_ANY);
	m_hostSkill.EnableDocking(CBRS_ALIGN_ANY);
	m_hostBot.EnableDocking(CBRS_ALIGN_ANY);
	m_hostDirection.EnableDocking(CBRS_ALIGN_ANY);
	m_hostProperties.EnableDocking(CBRS_ALIGN_ANY);
	return TRUE;
}

void CMainFrame::DockPanes()
{
	// right: the spline, skill, bot and direction panes as tabs, the properties under them
	CDockablePane* pTabs = NULL;
	DockPane(&m_hostSpline);
	m_hostSkill.AttachToTabWnd(&m_hostSpline, DM_SHOW, FALSE, &pTabs);
	m_hostBot.AttachToTabWnd(&m_hostSpline, DM_SHOW, FALSE, &pTabs);
	m_hostDirection.AttachToTabWnd(&m_hostSpline, DM_SHOW, FALSE, &pTabs);
	m_hostSpline.ShowPane(TRUE, FALSE, TRUE);

	m_hostProperties.DockToWindow(pTabs, CBRS_ALIGN_BOTTOM);

	// bottom: the control pane, the script as its other tab
	CDockablePane* pBottomTabs = NULL;
	DockPane(&m_hostControl);
	m_hostScript.AttachToTabWnd(&m_hostControl, DM_SHOW, FALSE, &pBottomTabs);
	m_hostControl.ShowPane(TRUE, FALSE, TRUE);

	RecalcLayout();
}

BOOL CMainFrame::PreCreateWindow(CREATESTRUCT& cs)
{
	if( !CFrameWndEx::PreCreateWindow(cs) )
		return FALSE;
	// TODO: Modify the Window class or styles here by modifying
	//  the CREATESTRUCT cs

	cs.style |= WS_CLIPCHILDREN|WS_CLIPSIBLINGS;
	return TRUE;
}

void CMainFrame::OnDestroy()
{
	CFrameWndEx::OnDestroy();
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

void CMainFrame::OnSplinemarkControlline()
{
	// TODO: 여기에 명령 처리기 코드를 추가합니다.

	BYTE byMarkFlags = CNtlDTRender::GetRenderMarkFlags();
	if(byMarkFlags & DT_RENDER_MARK_CONTROL_POINT)
		CNtlDTRender::ExcludeRenderMarkFlag(DT_RENDER_MARK_CONTROL_POINT);
	else
		CNtlDTRender::IncludeRenderMarkFlag(DT_RENDER_MARK_CONTROL_POINT);
}

void CMainFrame::OnSplinemarkCurveline()
{
	// TODO: 여기에 명령 처리기 코드를 추가합니다.
	BYTE byMarkFlags = CNtlDTRender::GetRenderMarkFlags();
	if(byMarkFlags & DT_RENDER_MARK_CURVE_POINT)
		CNtlDTRender::ExcludeRenderMarkFlag(DT_RENDER_MARK_CURVE_POINT);
	else
		CNtlDTRender::IncludeRenderMarkFlag(DT_RENDER_MARK_CURVE_POINT);
}

void CMainFrame::OnSplinemarkCurverotateline()
{
	// TODO: 여기에 명령 처리기 코드를 추가합니다.
	BYTE byMarkFlags = CNtlDTRender::GetRenderMarkFlags();
	if(byMarkFlags & DT_RENDER_MARK_CURVE_ROTATE)
		CNtlDTRender::ExcludeRenderMarkFlag(DT_RENDER_MARK_CURVE_ROTATE);
	else
		CNtlDTRender::IncludeRenderMarkFlag(DT_RENDER_MARK_CURVE_ROTATE);
}

void CMainFrame::OnUpdateSplinemarkControlline(CCmdUI *pCmdUI)
{
	// TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.

	BYTE byMarkFlags = CNtlDTRender::GetRenderMarkFlags();
	if(byMarkFlags & DT_RENDER_MARK_CONTROL_POINT)
		pCmdUI->SetCheck(TRUE);
	else
		pCmdUI->SetCheck(FALSE);
}

void CMainFrame::OnSplinemarkCurveCustomdataVisible()
{
	// TODO: 여기에 명령 처리기 코드를 추가합니다.
	if(IsCustomDataRender())
		EnableCustomDataRender(FALSE);
	else
		EnableCustomDataRender(TRUE);
}

void CMainFrame::OnUpdateSplinemarkCurveCustomdataVisible(CCmdUI *pCmdUI)
{
	// TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
	if(IsCustomDataRender())
		pCmdUI->SetCheck(TRUE);
	else
		pCmdUI->SetCheck(FALSE);
}


void CMainFrame::OnUpdateSplinemarkCurveline(CCmdUI *pCmdUI)
{
	// TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.

	BYTE byMarkFlags = CNtlDTRender::GetRenderMarkFlags();
	if(byMarkFlags & DT_RENDER_MARK_CURVE_POINT)
		pCmdUI->SetCheck(TRUE);
	else
		pCmdUI->SetCheck(FALSE);
}

void CMainFrame::OnUpdateSplinemarkCurverotateline(CCmdUI *pCmdUI)
{
	// TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
	BYTE byMarkFlags = CNtlDTRender::GetRenderMarkFlags();
	if(byMarkFlags & DT_RENDER_MARK_CURVE_ROTATE)
		pCmdUI->SetCheck(TRUE);
	else
		pCmdUI->SetCheck(FALSE);
}

void CMainFrame::OnRenderviewWorldrenderOnoff()
{
	// TODO: 여기에 명령 처리기 코드를 추가합니다.

	CNtlPLGlobal::m_bWorldTerrainVisible = !CNtlPLGlobal::m_bWorldTerrainVisible;
}

void CMainFrame::OnUpdateRenderviewWorldrenderOnoff(CCmdUI *pCmdUI)
{
	// TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
	if(CNtlPLGlobal::m_bWorldTerrainVisible)
		pCmdUI->SetCheck(TRUE);
	else
		pCmdUI->SetCheck(FALSE);
}


void CMainFrame::OnSelchangeEditMode() 
{
	CMFCToolBarComboBoxButton* pCombo = CMFCToolBarComboBoxButton::GetByCmd(ID_EDIT_MODE_COMBO);
	if(pCombo == NULL)
		return;

	int nCurSel = pCombo->GetCurSel();

	SetEditModeType( (EEditModeType)nCurSel );

	if(GetEditModeType() == EDIT_MODE_FREE_CAMERA)
	{
		CNtlSLEventGenerator::CameraFree();
	}
	else
	{
		CNtlSLEventGenerator::CameraControlDelete(CAMERA_CONTROL_FREE);
	}
}

void CMainFrame::OnWorldChange()
{
	// TODO: 여기에 명령 처리기 코드를 추가합니다.

	EEditModeType eEditMode = GetEditModeType();

	if(eEditMode != EDIT_MODE_THIRD_CAMERA)
	{
		AfxMessageBox("Current mode is not third camera !!!");
		return;
	}

	CViewControlDlg dlg;
	dlg.m_eType = EWORLD_CHANGE;
	dlg.DoModal();
}

void CMainFrame::OnAvatrRaceClassGender()
{
	EEditModeType eEditMode = GetEditModeType();

	if(eEditMode != EDIT_MODE_THIRD_CAMERA)
	{
		AfxMessageBox("Current mode is not third camera !!!");
		return;
	}

	CViewControlDlg dlg;
	dlg.m_eType = EAVATAR_RACE;
	dlg.DoModal();
}

void CMainFrame::OnAvatarTeleport()
{
	// TODO: 여기에 명령 처리기 코드를 추가합니다.

	EEditModeType eEditMode = GetEditModeType();

	if(eEditMode != EDIT_MODE_THIRD_CAMERA)
	{
		AfxMessageBox("Current mode is not third camera !!!");
		return;
	}

	CViewControlDlg dlg;
	dlg.m_eType = EAVATAR_TELEPORT;
	dlg.DoModal();
}

void CMainFrame::OnAvatarSpeed()
{
	// TODO: 여기에 명령 처리기 코드를 추가합니다.

	EEditModeType eEditMode = GetEditModeType();

	if(eEditMode != EDIT_MODE_THIRD_CAMERA)
	{
		AfxMessageBox("Current mode is not third camera !!!");
		return;
	}

	CViewControlDlg dlg;
	dlg.m_eType = EAVATAR_SPEED;
	dlg.DoModal();
}

void CMainFrame::OnOptionSound()
{
	// TODO: 여기에 명령 처리기 코드를 추가합니다.
	CSoundOption dlgSoundOption;
	dlgSoundOption.DoModal();
}

void CMainFrame::SetDirectionProperty(CNtlSLTBCrowdController* pController)
{
	if( !m_pDirectionController )
		return;

	if( m_pDirectionController->GetSafeHwnd() == 0)
	{
		m_pDirectionController->Create(_T("STATIC"), NULL, WS_CHILD|WS_CLIPCHILDREN|WS_CLIPSIBLINGS, CRect(0, 0, 0, 0), this, 0);
	}

	m_pDirectionController->SetProperty(pController);
	m_hostProperties.Attach( m_pDirectionController );
}

void CMainFrame::SetDirectionProperty(BYTE byNodeType, CNtlSLCENode* pNode)
{
	switch( byNodeType )
	{
	case CNtlSLCENode::E_CE_EFFECT:
		{
			if( !m_pDirectionPropEffect )
				break;

			if( m_pDirectionPropEffect->GetSafeHwnd() == 0)
			{
				m_pDirectionPropEffect->Create(_T("STATIC"), NULL, WS_CHILD|WS_CLIPCHILDREN|WS_CLIPSIBLINGS, CRect(0, 0, 0, 0), this, 0);
			}

			m_pDirectionPropEffect->SetProperty(pNode);
			m_hostProperties.Attach( m_pDirectionPropEffect );
			break;
		}
	case CNtlSLCENode::E_CE_SOUND:
		{
			if( !m_pDirectionPropSound )
				break;

			if( m_pDirectionPropSound->GetSafeHwnd() == 0)
			{
				m_pDirectionPropSound->Create(_T("STATIC"), NULL, WS_CHILD|WS_CLIPCHILDREN|WS_CLIPSIBLINGS, CRect(0, 0, 0, 0), this, 0);
			}

			m_pDirectionPropSound->SetProperty(pNode);
			m_hostProperties.Attach( m_pDirectionPropSound );
			break;
		}
	case CNtlSLCENode::E_CE_JUDGE:
		{
			m_pDirectionPropRefree = (CDirectionPropRefreeView*)m_hostProperties.AttachView(this, RUNTIME_CLASS(CDirectionPropRefreeView));
			m_pDirectionPropRefree->SetProperty(pNode);
			break;
		}
	default:
		{
			NTL_ASSERT(false, "CMainFrame::SetDirectionProperty, Invalid direction item type");
			break;
		}
	}
}
