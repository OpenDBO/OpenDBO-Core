#pragma once

#include <vector>

/**
* \brief A picture file in memory, as the dialogs of the editor draw it: 24-bit BGR rows from the bottom up,
* each padded to four bytes like the bits of a DIB.
*
* Reads through the Windows Imaging Component (dds, png, bmp, jpg); it replaces the GFL library, which only exists for x86.
*/
class CVenusImage
{
public:
	/// Reads a picture file; FALSE leaves the image empty.
	BOOL	Load(const char* pszPathName);

	/// Scales the picture to the size, bilinear.
	void	Resize(int nWidth, int nHeight);

	/// Draws the whole picture stretched to the rectangle.
	void	Draw(HDC hDC, int x, int y, int nWidth, int nHeight) const;

	BOOL	IsEmpty() const		{ return m_vecBits.empty(); }
	int		GetWidth() const	{ return m_nWidth; }
	int		GetHeight() const	{ return m_nHeight; }

private:
	int		GetStride() const	{ return (m_nWidth * 3 + 3) & ~3; }

	int					m_nWidth = 0;
	int					m_nHeight = 0;
	std::vector<BYTE>	m_vecBits;
};
