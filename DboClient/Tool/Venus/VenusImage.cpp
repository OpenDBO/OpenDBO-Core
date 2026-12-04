#include "stdafx.h"
#include "VenusImage.h"

#include <wincodec.h>
#include <atlbase.h>

#pragma comment(lib, "windowscodecs.lib")

BOOL CVenusImage::Load(const char* pszPathName)
{
	m_nWidth = m_nHeight = 0;
	m_vecBits.clear();

	if(pszPathName == NULL || pszPathName[0] == '\0')
		return FALSE;

	// COM is set up by AfxOleInit on the UI thread; the factory lives only as long as the load, so none outlives COM
	CComPtr<IWICImagingFactory> pFactory;
	if(FAILED(CoCreateInstance(CLSID_WICImagingFactory, NULL, CLSCTX_INPROC_SERVER, IID_PPV_ARGS(&pFactory))))
		return FALSE;

	CComPtr<IWICBitmapDecoder> pDecoder;
	CComPtr<IWICBitmapFrameDecode> pFrame;
	CComPtr<IWICBitmapSource> pBGR;
	const CStringW strPathName(pszPathName);

	// the first frame (top mip of a dds), alpha dropped
	if(FAILED(pFactory->CreateDecoderFromFilename(strPathName, NULL, GENERIC_READ, WICDecodeMetadataCacheOnDemand, &pDecoder)) ||
		FAILED(pDecoder->GetFrame(0, &pFrame)) ||
		FAILED(WICConvertBitmapSource(GUID_WICPixelFormat24bppBGR, pFrame, &pBGR)))
		return FALSE;

	UINT uiWidth = 0, uiHeight = 0;
	if(FAILED(pBGR->GetSize(&uiWidth, &uiHeight)) || uiWidth == 0 || uiHeight == 0)
		return FALSE;

	m_nWidth = static_cast<int>(uiWidth);
	m_nHeight = static_cast<int>(uiHeight);
	m_vecBits.resize(static_cast<size_t>(GetStride()) * m_nHeight);

	// WIC gives the rows from the top, a DIB keeps them from the bottom: read one row at a time into place
	for(int y = 0; y < m_nHeight; ++y)
	{
		const WICRect rcRow = { 0, y, m_nWidth, 1 };
		BYTE* pRow = &m_vecBits[static_cast<size_t>(m_nHeight - 1 - y) * GetStride()];
		if(FAILED(pBGR->CopyPixels(&rcRow, GetStride(), GetStride(), pRow)))
		{
			m_nWidth = m_nHeight = 0;
			m_vecBits.clear();
			return FALSE;
		}
	}

	return TRUE;
}

void CVenusImage::Resize(int nWidth, int nHeight)
{
	if(IsEmpty() || nWidth <= 0 || nHeight <= 0 || (nWidth == m_nWidth && nHeight == m_nHeight))
		return;

	const int nDstStride = (nWidth * 3 + 3) & ~3;
	std::vector<BYTE> vecDst(static_cast<size_t>(nDstStride) * nHeight);

	const float fScaleX = static_cast<float>(m_nWidth) / nWidth;
	const float fScaleY = static_cast<float>(m_nHeight) / nHeight;

	for(int y = 0; y < nHeight; ++y)
	{
		// sample at the centre of the destination texel
		const float fY = max(0.0f, (y + 0.5f) * fScaleY - 0.5f);
		const int y0 = min(static_cast<int>(fY), m_nHeight - 1);
		const int y1 = min(y0 + 1, m_nHeight - 1);
		const float fv = fY - y0;

		const BYTE* pRow0 = &m_vecBits[static_cast<size_t>(y0) * GetStride()];
		const BYTE* pRow1 = &m_vecBits[static_cast<size_t>(y1) * GetStride()];
		BYTE* pDst = &vecDst[static_cast<size_t>(y) * nDstStride];

		for(int x = 0; x < nWidth; ++x)
		{
			const float fX = max(0.0f, (x + 0.5f) * fScaleX - 0.5f);
			const int x0 = min(static_cast<int>(fX), m_nWidth - 1);
			const int x1 = min(x0 + 1, m_nWidth - 1);
			const float fu = fX - x0;

			for(int c = 0; c < 3; ++c)
			{
				const float fTop = pRow0[x0 * 3 + c] + (pRow0[x1 * 3 + c] - pRow0[x0 * 3 + c]) * fu;
				const float fBottom = pRow1[x0 * 3 + c] + (pRow1[x1 * 3 + c] - pRow1[x0 * 3 + c]) * fu;
				pDst[x * 3 + c] = static_cast<BYTE>(fTop + (fBottom - fTop) * fv + 0.5f);
			}
		}
	}

	m_nWidth = nWidth;
	m_nHeight = nHeight;
	m_vecBits.swap(vecDst);
}

void CVenusImage::Draw(HDC hDC, int x, int y, int nWidth, int nHeight) const
{
	if(IsEmpty())
		return;

	BITMAPINFOHEADER sInfo = {};
	sInfo.biSize		= sizeof(sInfo);
	sInfo.biWidth		= m_nWidth;
	sInfo.biHeight		= m_nHeight;	// positive: bottom-up rows
	sInfo.biPlanes		= 1;
	sInfo.biBitCount	= 24;
	sInfo.biCompression	= BI_RGB;
	sInfo.biSizeImage	= static_cast<DWORD>(m_vecBits.size());

	StretchDIBits(hDC, x, y, nWidth, nHeight, 0, 0, m_nWidth, m_nHeight, m_vecBits.data(),
		reinterpret_cast<const BITMAPINFO*>(&sInfo), DIB_RGB_COLORS, SRCCOPY);
}
