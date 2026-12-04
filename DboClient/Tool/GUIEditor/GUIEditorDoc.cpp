// GUIEditorDoc.cpp : CGUIEditorDoc 클래스의 구현
//

#include "stdafx.h"
#include "GUIEditor.h"

#include "GUIEditorDoc.h"

#ifdef _DEBUG
#define new DEBUG_NEW
#endif

CGUIEditorDoc* g_pDocument = NULL;


// CGUIEditorDoc

IMPLEMENT_DYNCREATE(CGUIEditorDoc, CDocument)

BEGIN_MESSAGE_MAP(CGUIEditorDoc, CDocument)
	ON_COMMAND(ID_FILE_OPEN, &CGUIEditorDoc::OnFileOpen)
	ON_COMMAND(ID_FILE_SAVE, &CGUIEditorDoc::OnFileSave)
	ON_COMMAND(ID_FILE_SAVE_AS, &CGUIEditorDoc::OnFileSave)
END_MESSAGE_MAP()

// The document itself holds nothing: File > Open loads a .rsr, .srf or picture as the file tree does,
// and File > Save writes the loaded resource and surface lists (each asks where).
void CGUIEditorDoc::OnFileOpen()
{
	CFileDialog dialog( TRUE, NULL, NULL, OFN_HIDEREADONLY | OFN_FILEMUSTEXIST,
		"GUI files (*.rsr;*.srf;*.png;*.dds;*.bmp;*.tga)|*.rsr;*.srf;*.png;*.dds;*.bmp;*.tga|"
		"Resource lists (*.rsr)|*.rsr|Surface lists (*.srf)|*.srf|Pictures (*.png;*.dds;*.bmp;*.tga)|*.png;*.dds;*.bmp;*.tga|"
		"All files (*.*)|*.*||" );
	CString strWorkDir = m_DataManager.GetWorkDir();
	dialog.m_ofn.lpstrInitialDir = (LPCTSTR)strWorkDir;
	if( dialog.DoModal() != IDOK )
		return;

	if( !m_DataManager.OpenFile( dialog.GetPathName() ) )
		AfxMessageBox( "Can not open " + dialog.GetPathName() + ".\nGUIEditor opens resource lists (.rsr), surface lists (.srf) and PNG, DDS, BMP or TGA pictures.", MB_ICONWARNING );
}

void CGUIEditorDoc::OnFileSave()
{
	if( !m_DataManager.IsRsrFileLoad() && !m_DataManager.IsSrfFileLoad() )
	{
		AfxMessageBox( "Open a resource list (.rsr) or a surface list (.srf) first.", MB_ICONINFORMATION );
		return;
	}

	if( m_DataManager.IsRsrFileLoad() )
		m_DataManager.SaveRsrFile();
	if( m_DataManager.IsSrfFileLoad() )
		m_DataManager.SaveSrfFile();
}


// CGUIEditorDoc 생성/소멸

CGUIEditorDoc::CGUIEditorDoc()
{
	// TODO: 여기에 일회성 생성 코드를 추가합니다.
	g_pDocument = this;
}

CGUIEditorDoc::~CGUIEditorDoc()
{
}

BOOL CGUIEditorDoc::OnNewDocument()
{
	if (!CDocument::OnNewDocument())
		return FALSE;

	// TODO: 여기에 다시 초기화 코드를 추가합니다.
	// SDI 문서는 이 문서를 다시 사용합니다.

	return TRUE;
}




// CGUIEditorDoc serialization

void CGUIEditorDoc::Serialize(CArchive& ar)
{
	if (ar.IsStoring())
	{
		// TODO: 여기에 저장 코드를 추가합니다.
	}
	else
	{
		// TODO: 여기에 로딩 코드를 추가합니다.
	}
}


// CGUIEditorDoc 진단

#ifdef _DEBUG
void CGUIEditorDoc::AssertValid() const
{
	CDocument::AssertValid();
}

void CGUIEditorDoc::Dump(CDumpContext& dc) const
{
	CDocument::Dump(dc);
}
#endif //_DEBUG


// CGUIEditorDoc 명령
