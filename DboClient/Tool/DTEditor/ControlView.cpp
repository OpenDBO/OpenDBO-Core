// ControlView.cpp : 구현 파일입니다.
//

#include "stdafx.h"
#include "DTEditor.h"
#include "ControlView.h"


// CControlView

IMPLEMENT_DYNCREATE(CControlView, CResizeFormView)

CControlView::CControlView()
	: CResizeFormView(CControlView::IDD)
{

}

CControlView::~CControlView()
{
}

void CControlView::DoDataExchange(CDataExchange* pDX)
{
	CResizeFormView::DoDataExchange(pDX);
}

BEGIN_MESSAGE_MAP(CControlView, CResizeFormView)
END_MESSAGE_MAP()


// CControlView 진단입니다.

#ifdef _DEBUG
void CControlView::AssertValid() const
{
	CResizeFormView::AssertValid();
}

#ifndef _WIN32_WCE
void CControlView::Dump(CDumpContext& dc) const
{
	CResizeFormView::Dump(dc);
}
#endif
#endif //_DEBUG


// CControlView 메시지 처리기입니다.
