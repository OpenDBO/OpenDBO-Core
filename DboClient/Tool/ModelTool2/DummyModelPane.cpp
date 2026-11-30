// DummyModelPane.cpp : implementation file
//

#include "stdafx.h"
#include "ModelTool2.h"
#include "DummyModelPane.h"


// CDummyModelPane

IMPLEMENT_DYNCREATE(CDummyModelPane, CResizeFormView)

CDummyModelPane::CDummyModelPane()
	: CResizeFormView(CDummyModelPane::IDD)
{
    m_pCharacter = NULL;
    m_fSensitive = 0.05f;
}

CDummyModelPane::~CDummyModelPane()
{
    if(m_pCharacter)
    {
        m_pCharacter->Destroy();
        delete m_pCharacter;
        m_pCharacter= NULL;
    }
}

void CDummyModelPane::DoDataExchange(CDataExchange* pDX)
{
    CResizeFormView::DoDataExchange(pDX);
    DDX_Control(pDX, IDC_EDIT_FILENAME, m_edClumpName);
    DDX_Control(pDX, IDC_CHECK_VISIBLE, m_ckVisible);
    DDX_Control(pDX, IDC_EDIT_POSX, m_edPosX);
    DDX_Control(pDX, IDC_EDIT_POSY, m_edPosY);
    DDX_Control(pDX, IDC_SPIN1, m_spPosX);
    DDX_Control(pDX, IDC_SPIN2, m_spPosZ);
}

BEGIN_MESSAGE_MAP(CDummyModelPane, CResizeFormView)
    ON_EN_CHANGE(IDC_EDIT_FILENAME, &CDummyModelPane::OnEnChangeEditFilename)
    ON_BN_CLICKED(IDC_CHECK_VISIBLE, &CDummyModelPane::OnBnClickedCheckVisible)
    ON_EN_CHANGE(IDC_EDIT_POSX, &CDummyModelPane::OnEnChangeEditPosx)
    ON_EN_CHANGE(IDC_EDIT_POSY, &CDummyModelPane::OnEnChangeEditPosy)
    ON_NOTIFY(UDN_DELTAPOS, IDC_SPIN1, &CDummyModelPane::OnDeltaposSpin1)
    ON_NOTIFY(UDN_DELTAPOS, IDC_SPIN2, &CDummyModelPane::OnDeltaposSpin2)
END_MESSAGE_MAP()


// CDummyModelPane diagnostics

#ifdef _DEBUG
void CDummyModelPane::AssertValid() const
{
	CResizeFormView::AssertValid();
}

#ifndef _WIN32_WCE
void CDummyModelPane::Dump(CDumpContext& dc) const
{
	CResizeFormView::Dump(dc);
}
#endif
#endif //_DEBUG


// CDummyModelPane message handlers

void CDummyModelPane::OnInitialUpdate()
{
    CResizeFormView::OnInitialUpdate();

    CHAR szOpenFilter[] = "Clump File (*.dff)|*.dff||";
    m_edClumpName.EnableFileBrowseButton(NULL, szOpenFilter);
}

void CDummyModelPane::OnEnChangeEditFilename()
{
    USES_CONVERSION;

    CString strFileName;
    m_edClumpName.GetWindowText(strFileName);

    if(m_pCharacter)
    {
        m_pCharacter->LoadClump((LPSTR)(LPCSTR)(strFileName));
    }
    else
    {
        m_pCharacter = new CMTCharacter();
        m_pCharacter->Create();
        if(m_pCharacter->LoadClump((LPSTR)(LPCSTR)(strFileName)))
        {
            // beside the edited model; the edit boxes place it again when they change
            m_edPosX.SetWindowText("1.50");
            m_edPosY.SetWindowText("0.00");
            PlaceModel();
        }

        m_ckVisible.EnableWindow(TRUE);
        m_edPosX.EnableWindow(TRUE);
        m_edPosY.EnableWindow(TRUE);
    }

    m_ckVisible.SetCheck(TRUE);
}

void CDummyModelPane::OnBnClickedCheckVisible()
{
    BOOL bCheck = m_ckVisible.GetCheck();
    if(m_pCharacter)
    {
        m_pCharacter->SetVisible(bCheck);
    }
}

void CDummyModelPane::PlaceModel()
{
    if(!m_pCharacter)
        return;

    CString strPosX, strPosZ;
    m_edPosX.GetWindowText(strPosX);
    m_edPosY.GetWindowText(strPosZ);

    // the edit boxes hold the offset from the edited model, the stage turns and moves it
    RwV3d vOffset;
    vOffset.x = (RwReal)atof(strPosX);
    vOffset.y = 0.0f;
    vOffset.z = (RwReal)atof(strPosZ);

    RwV3d vPos = CModelToolApplication::GetInstance()->ToStage(vOffset);
    m_pCharacter->SetPosition(&vPos);
    m_pCharacter->SetAngleY(CModelToolApplication::GetInstance()->GetStageAngle());
}

void CDummyModelPane::OnEnChangeEditPosx()
{
    PlaceModel();
}

void CDummyModelPane::OnEnChangeEditPosy()
{
    PlaceModel();
}

void CDummyModelPane::OnDeltaposSpin1(NMHDR *pNMHDR, LRESULT *pResult)
{
    LPNMUPDOWN pNMUpDown = reinterpret_cast<LPNMUPDOWN>(pNMHDR);
    CString strPosX;
    RwReal  fPosX;
    m_edPosX.GetWindowText(strPosX);
    fPosX = (RwReal)atof(strPosX);

    if(pNMUpDown->iDelta < 0)
    {
        fPosX += m_fSensitive;
    }
    else
    {
        fPosX -= m_fSensitive;
    }

    strPosX.Format("%.2f", fPosX);
    m_edPosX.SetWindowText(strPosX);
    
    *pResult = 0;
}

void CDummyModelPane::OnDeltaposSpin2(NMHDR *pNMHDR, LRESULT *pResult)
{
    LPNMUPDOWN pNMUpDown = reinterpret_cast<LPNMUPDOWN>(pNMHDR);
    CString strPosZ;
    RwReal  fPosZ;
    m_edPosY.GetWindowText(strPosZ);
    fPosZ = (RwReal)atof(strPosZ);

    if(pNMUpDown->iDelta < 0)
    {
        fPosZ += m_fSensitive;
    }
    else
    {
        fPosZ -= m_fSensitive;
    }

    strPosZ.Format("%.2f", fPosZ);
    m_edPosY.SetWindowText(strPosZ);

    *pResult = 0;
}
