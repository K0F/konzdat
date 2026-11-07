#!/usr/bin/env python3
import os
import re
import subprocess
import glob

KONZDAT_ROOT = "/home/kof/src/konzdat"
CLANKY_DIR = os.path.join(KONZDAT_ROOT, "clanky")
ISSUES_DIR = os.path.join(KONZDAT_ROOT, "issues")

TARGET_SIG_MD = "--τέχνη & kof"
TARGET_SIG_TXT = "--τέχνη & kof"
TARGET_SIG_HTML = '<p class="signature" style="text-align:right; font-weight:bold; margin-top:16px;">--τέχνη &amp; kof</p>'
TARGET_SIG_TEX = r"\par\vspace{4pt}\hfill{\footnotesize\textbf{--τέχνη \& kof}}"

def update_clanek(art_dir):
    slug = os.path.basename(art_dir)
    print(f"\n=== Processing Article: {slug} ===")

    # 1. clanek.md
    md_file = os.path.join(art_dir, "clanek.md")
    if os.path.exists(md_file):
        with open(md_file, "r", encoding="utf-8") as f:
            content = f.read()
        # Remove any existing trailing signature
        content = re.sub(r"\n+(--kof & τέχνη|--τέχνη & kof|--kof|\*\*--kof\*\*)\s*$", "", content.strip())
        content = content + "\n\n" + TARGET_SIG_MD + "\n"
        with open(md_file, "w", encoding="utf-8") as f:
            f.write(content)
        print("  [OK] clanek.md updated")

    # 2. clanek.txt
    txt_file = os.path.join(art_dir, "clanek.txt")
    if os.path.exists(txt_file):
        with open(txt_file, "r", encoding="utf-8") as f:
            content = f.read()
        # Check if ends with separator line
        has_banner = False
        banner_pattern = r"\n(=+\s*)$"
        m_banner = re.search(banner_pattern, content)
        if m_banner:
            banner = m_banner.group(1).strip()
            content = re.sub(banner_pattern, "", content)
            has_banner = True

        content = re.sub(r"\n+(--kof & τέχνη|--τέχνη & kof|--kof)\s*$", "", content.strip())
        content = content + "\n\n" + TARGET_SIG_TXT + "\n"
        if has_banner:
            content = content + "="*76 + "\n"
        with open(txt_file, "w", encoding="utf-8") as f:
            f.write(content)
        print("  [OK] clanek.txt updated")

    # 3. clanek.html
    html_file = os.path.join(art_dir, "clanek.html")
    if os.path.exists(html_file):
        with open(html_file, "r", encoding="utf-8") as f:
            content = f.read()
        # Remove existing signatures
        content = re.sub(r'<div class="sign">.*?</div>', '', content)
        content = re.sub(r'<p class="signature".*?</p>', '', content)
        content = re.sub(r'<p style="text-align:right; font-weight:bold;[^"]*">.*?</p>', '', content)

        # Place before closing div of article-body or before footer
        if '</div>\n    </main>' in content:
            content = content.replace('</div>\n    </main>', f'    {TARGET_SIG_HTML}\n        </div>\n    </main>')
        elif '</div>\n\n<div class="footer">' in content:
            content = content.replace('</div>\n\n<div class="footer">', f'  {TARGET_SIG_HTML}\n</div>\n\n<div class="footer">')
        elif '</div>\n<div class="footer">' in content:
            content = content.replace('</div>\n<div class="footer">', f'  {TARGET_SIG_HTML}\n</div>\n<div class="footer">')
        else:
            # Fallback before </body>
            content = content.replace('</body>', f'{TARGET_SIG_HTML}\n</body>')

        with open(html_file, "w", encoding="utf-8") as f:
            f.write(content)
        print("  [OK] clanek.html updated")

    # 4. clanek.tex
    tex_file = os.path.join(art_dir, "clanek.tex")
    if os.path.exists(tex_file):
        with open(tex_file, "r", encoding="utf-8") as f:
            content = f.read()

        # Remove existing signatures
        content = re.sub(r"\\textbf\{--kof\}\s*", "", content)
        content = re.sub(r"\\textbf\{--kof & τέχνη\}\s*", "", content)
        content = re.sub(r"\\textbf\{--τέχνη \\& kof\}\s*", "", content)
        content = re.sub(r"\\par\\vspace\{[^\}]+\}\\hfill\{\\footnotesize\\textbf\{[^}]+\}\}\s*", "", content)

        # Insert before \end{multicols}
        if r"\end{multicols}" in content:
            content = content.replace(r"\end{multicols}", f"{TARGET_SIG_TEX}\n\\end{{multicols}}")
        else:
            content = content.replace(r"\end{document}", f"{TARGET_SIG_TEX}\n\\end{{document}}")

        with open(tex_file, "w", encoding="utf-8") as f:
            f.write(content)
        print("  [OK] clanek.tex updated")

        # Recompile PDF
        cmd = ["xelatex", "-interaction=nonstopmode", f"-output-directory={art_dir}", tex_file]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if res.returncode == 0:
            print("  [OK] clanek.pdf recompiled successfully")
        else:
            print("  [WARN] XeLaTeX returned code", res.returncode)

def update_issues():
    print("\n=== Processing Issues in Konzdat ===")
    for issue_dir in sorted(glob.glob(os.path.join(ISSUES_DIR, "*"))):
        if not os.path.isdir(issue_dir):
            continue
        iname = os.path.basename(issue_dir)
        print(f"\n--- Checking issue: {iname} ---")
        
        # MD
        md = os.path.join(issue_dir, "issue.md")
        if os.path.exists(md):
            with open(md, "r", encoding="utf-8") as f:
                c = f.read()
            c2 = re.sub(r"(?m)^--kof\s*$", "--τέχνη & kof", c)
            c2 = re.sub(r"(?m)^--kof & τέχνη\s*$", "--τέχνη & kof", c2)
            c2 = c2.replace("povinný autorský podpis --kof na konci", "povinný autorský podpis --τέχνη & kof na konci")
            if c2 != c:
                with open(md, "w", encoding="utf-8") as f:
                    f.write(c2)
                print("  [OK] issue.md updated")

        # TXT
        txt = os.path.join(issue_dir, "issue.txt")
        if os.path.exists(txt):
            with open(txt, "r", encoding="utf-8") as f:
                c = f.read()
            c2 = re.sub(r"(?m)^--kof\s*$", "--τέχνη & kof", c)
            c2 = re.sub(r"(?m)^--kof & τέχνη\s*$", "--τέχνη & kof", c2)
            if c2 != c:
                with open(txt, "w", encoding="utf-8") as f:
                    f.write(c2)
                print("  [OK] issue.txt updated")

        # HTML
        html = os.path.join(issue_dir, "issue.html")
        if os.path.exists(html):
            with open(html, "r", encoding="utf-8") as f:
                c = f.read()
            c2 = c.replace(">--kof</div>", ">--τέχνη &amp; kof</div>")
            c2 = c2.replace(">--kof &amp; τέχνη</div>", ">--τέχνη &amp; kof</div>")
            c2 = c2.replace(">--kof & τέχνη</div>", ">--τέχνη &amp; kof</div>")
            if c2 != c:
                with open(html, "w", encoding="utf-8") as f:
                    f.write(c2)
                print("  [OK] issue.html updated")

        # TEX
        tex = os.path.join(issue_dir, "issue.tex")
        if os.path.exists(tex):
            with open(tex, "r", encoding="utf-8") as f:
                c = f.read()
            c2 = c.replace(r"\textbf{--kof}", r"\textbf{--τέχνη \& kof}")
            c2 = c2.replace(r"\textbf{--kof & τέχνη}", r"\textbf{--τέχνη \& kof}")
            c2 = c2.replace(r"{\footnotesize\textbf{--kof}}", r"{\footnotesize\textbf{--τέχνη \& kof}}")
            c2 = c2.replace(r"{\footnotesize\textbf{--kof \& τέχνη}}", r"{\footnotesize\textbf{--τέχνη \& kof}}")
            if c2 != c:
                with open(tex, "w", encoding="utf-8") as f:
                    f.write(c2)
                print("  [OK] issue.tex updated")
                # Recompile XeLaTeX
                cmd = ["xelatex", "-interaction=nonstopmode", f"-output-directory={issue_dir}", tex]
                res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                if res.returncode == 0:
                    print("  [OK] issue.pdf recompiled")
                else:
                    print("  [WARN] XeLaTeX warning on", iname)

def main():
    art_dirs = sorted(glob.glob(os.path.join(CLANKY_DIR, "[0-9]*")))
    for ad in art_dirs:
        if os.path.isdir(ad):
            update_clanek(ad)
    update_issues()
    print("\n[DONE] All articles and issues updated with signature '--τέχνη & kof'!")

if __name__ == "__main__":
    main()
