using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Runtime.InteropServices;

namespace MiHaeng4
{
    /// <summary>Microsoft Excel, started hidden and late bound so the tool builds without Office.</summary>
    public sealed class ExcelSession : IDisposable
    {
        private dynamic m_app;

        public ExcelSession()
        {
            Type type = Type.GetTypeFromProgID("Excel.Application");
            if (type == null)
                throw new InvalidOperationException("Microsoft Excel is not installed: reading and writing quest sheets needs it.");

            m_app = Activator.CreateInstance(type);
            m_app.Visible = false;
            m_app.DisplayAlerts = false;
            m_app.ScreenUpdating = false;
        }

        /// <summary>Opens a workbook; the caller closes it with <see cref="Close"/>.</summary>
        public object Open(string path, bool readOnly)
        {
            return m_app.Workbooks.Open(Path.GetFullPath(path), 0, readOnly);
        }

        public static void Close(object workbook, bool save)
        {
            if (workbook == null)
                return;

            dynamic book = workbook;
            if (save)
                book.Save();
            book.Close(false);
            Marshal.FinalReleaseComObject(workbook);
        }

        public void Dispose()
        {
            if (m_app == null)
                return;

            try
            {
                m_app.Quit();
            }
            finally
            {
                Marshal.FinalReleaseComObject(m_app);
                m_app = null;
                GC.Collect();
                GC.WaitForPendingFinalizers();
            }
        }
    }

    /// <summary>The used cells of a worksheet, read in one call.</summary>
    public sealed class SheetCells
    {
        private readonly object[,] m_values;
        private readonly int m_firstRow;
        private readonly int m_firstColumn;

        public SheetCells(object worksheet)
        {
            dynamic sheet = worksheet;
            dynamic used = sheet.UsedRange;
            m_firstRow = (int)used.Row;
            m_firstColumn = (int)used.Column;
            object value = used.Value2;
            m_values = value as object[,];
            if (m_values == null)
            {
                m_values = (object[,])Array.CreateInstance(typeof(object), new[] { 1, 1 }, new[] { 1, 1 });
                m_values[1, 1] = value;
            }
        }

        public int LastRow
        {
            get { return m_firstRow + m_values.GetLength(0) - 1; }
        }

        /// <summary>The text of a cell (1-based, as Excel counts), or null when it is empty.</summary>
        public string Text(int row, int column)
        {
            int r = row - m_firstRow + 1;
            int c = column - m_firstColumn + 1;
            if (r < 1 || c < 1 || r > m_values.GetLength(0) || c > m_values.GetLength(1))
                return null;

            object value = m_values[r, c];
            if (value == null)
                return null;

            return value is double ? ((double)value).ToString("R", CultureInfo.InvariantCulture) : value.ToString();
        }
    }

    /// <summary>
    /// A quest text sheet. A normal sheet has a quest per row: the id prefix in column B and the texts in fixed
    /// columns, each getting the prefix and its two-digit number as id. A "(Special)" sheet has a text per row: the
    /// id in column B and the text in columns C and H.
    /// </summary>
    public static class QuestSheet
    {
        /// <summary>The text columns of a normal sheet; text n (from 1) is in Columns[n].</summary>
        public static readonly int[] Columns =
        {
            0, 3, 4, 5, 12, 13, 17, 18, 19, 20, 21,
            42, 43, 44, 47, 142, 143, 144, 145, 146, 147,
            148, 149, 150, 151, 152, 153, 154, 155, 156, 157,
            158, 159, 160, 161, 162, 163, 164, 165, 166, 167,
            168, 169, 170, 171, 172, 173, 174, 175, 176,
        };

        private const int IdColumn = 2;
        private const int FirstRow = 2;
        private const int MetaTagOffset = 31;       // the metatag of a dialog column is 31 columns right of it
        private const int FirstDialogColumn = 147;
        private const int SpecialFirstColumn = 3;   // C
        private const int SpecialSecondColumn = 8;  // H
        public const string EmptyText = "@";

        public static bool IsSpecial(string path)
        {
            return Path.GetFileName(path).IndexOf("(SPECIAL)", StringComparison.OrdinalIgnoreCase) >= 0;
        }

        /// <summary>Reads the texts of the first worksheet of a quest sheet.</summary>
        public static List<QuestText> Read(ExcelSession excel, string path, Action<int, int> progress)
        {
            dynamic workbook = excel.Open(path, true);
            try
            {
                var cells = new SheetCells((object)workbook.Worksheets[1]);
                return IsSpecial(path) ? ReadSpecial(cells, progress) : ReadNormal(cells, progress);
            }
            finally
            {
                ExcelSession.Close((object)workbook, false);
            }
        }

        public static List<QuestText> ReadNormal(SheetCells cells, Action<int, int> progress)
        {
            var texts = new List<QuestText>();
            for (int row = FirstRow; row <= cells.LastRow; ++row)
            {
                Report(progress, row, cells.LastRow);
                string prefix = cells.Text(row, IdColumn);
                if (prefix == null)
                    continue;

                for (int n = 1; n < Columns.Length; ++n)
                {
                    string id = prefix + n.ToString("00", CultureInfo.InvariantCulture);
                    string text = cells.Text(row, Columns[n]);
                    text = text != null ? text.TrimStart(' ') : string.Empty;
                    texts.Add(new QuestText(id, text.Length > 0 ? GetMetaTag(cells, row, Columns[n]) + text : EmptyText));
                }
            }

            return texts;
        }

        public static List<QuestText> ReadSpecial(SheetCells cells, Action<int, int> progress)
        {
            var texts = new List<QuestText>();
            for (int row = FirstRow; row <= cells.LastRow; ++row)
            {
                Report(progress, row, cells.LastRow);
                string id = cells.Text(row, IdColumn);
                if (id == null)
                    continue;

                string text = cells.Text(row, SpecialFirstColumn) + cells.Text(row, SpecialSecondColumn);
                texts.Add(new QuestText(id, text.Length > 0 ? text : EmptyText));
            }

            return texts;
        }

        private static string GetMetaTag(SheetCells cells, int row, int column)
        {
            string tag = "5";
            if (column >= FirstDialogColumn)
            {
                string value = cells.Text(row, column + MetaTagOffset);
                value = value != null ? value.TrimStart(' ') : string.Empty;
                tag = value.Length > 0 ? value : "7";
            }

            return "[metatag = " + tag + "]";
        }

        /// <summary>Rewrites the [name] tags of the text cells of a quest sheet and saves it. Returns the number of changed cells.</summary>
        public static int ConvertTags(ExcelSession excel, string path, TagConverter converter, Action<int, int> progress)
        {
            dynamic workbook = excel.Open(path, false);
            bool save = false;
            try
            {
                dynamic sheet = workbook.Worksheets[1];
                var cells = new SheetCells((object)sheet);
                int[] columns = IsSpecial(path) ? new[] { SpecialFirstColumn, SpecialSecondColumn } : TextColumns();
                int changed = 0;
                for (int row = FirstRow; row <= cells.LastRow; ++row)
                {
                    Report(progress, row, cells.LastRow);
                    foreach (int column in columns)
                    {
                        string text = cells.Text(row, column);
                        if (text == null)
                            continue;

                        string converted = converter.Convert(text);
                        if (string.Equals(text, converted, StringComparison.Ordinal))
                            continue;

                        sheet.Cells[row, column].Value2 = converted;
                        ++changed;
                    }
                }

                save = changed > 0;
                return changed;
            }
            finally
            {
                ExcelSession.Close((object)workbook, save);
            }
        }

        private static int[] TextColumns()
        {
            var columns = new int[Columns.Length - 1];
            Array.Copy(Columns, 1, columns, 0, columns.Length);
            return columns;
        }

        private static void Report(Action<int, int> progress, int row, int lastRow)
        {
            if (progress != null && (row % 32 == 0 || row == lastRow))
                progress(row, lastRow);
        }
    }
}
