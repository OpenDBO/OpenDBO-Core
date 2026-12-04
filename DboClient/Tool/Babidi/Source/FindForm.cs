using System;
using System.Windows.Forms;

namespace Babidi
{
    /// <summary>A modeless find window: the main window searches its grid when <see cref="FindNext"/> is raised.</summary>
    public sealed class FindForm : Form
    {
        private readonly TextBox m_text = new TextBox { Width = 300 };
        private readonly CheckBox m_matchCase = new CheckBox { Text = "Match case", AutoSize = true };

        public FindForm()
        {
            Text = "Find";
            FormBorderStyle = FormBorderStyle.FixedToolWindow;
            ShowInTaskbar = false;
            StartPosition = FormStartPosition.CenterParent;
            AutoScaleMode = AutoScaleMode.Font;
            AutoSize = true;
            AutoSizeMode = AutoSizeMode.GrowAndShrink;
            Padding = new Padding(8);

            var next = new Button { Text = "Find next", AutoSize = true };
            var close = new Button { Text = "Close", AutoSize = true };
            next.Click += (s, e) => OnFindNext();
            close.Click += (s, e) => Hide();
            AcceptButton = next;
            CancelButton = close;

            var layout = new TableLayoutPanel { ColumnCount = 3, AutoSize = true, Dock = DockStyle.Fill };
            layout.Controls.Add(new Label { Text = "Find:", AutoSize = true, Anchor = AnchorStyles.Left }, 0, 0);
            layout.Controls.Add(m_text, 1, 0);
            layout.Controls.Add(next, 2, 0);
            layout.Controls.Add(m_matchCase, 1, 1);
            layout.Controls.Add(close, 2, 1);
            Controls.Add(layout);

            // closing only hides, so the text stays for F3
            FormClosing += (s, e) =>
            {
                if (e.CloseReason == CloseReason.UserClosing)
                {
                    e.Cancel = true;
                    Hide();
                }
            };
            Shown += (s, e) => m_text.SelectAll();
        }

        public event EventHandler FindNext;

        public string SearchText
        {
            get { return m_text.Text; }
        }

        public bool MatchCase
        {
            get { return m_matchCase.Checked; }
        }

        private void OnFindNext()
        {
            if (FindNext != null)
                FindNext(this, EventArgs.Empty);
        }
    }
}
