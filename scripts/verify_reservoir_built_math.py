#!/usr/bin/env python3
"""Check exact reservoir display equations in the actual MkDocs build."""
from pathlib import Path
from html.parser import HTMLParser
import argparse
import re

PAGE = Path("theory/paradigms/continual/replay-and-memory")
BODIES = (
    r"\frac{K}{t-1}\left(1-\frac1t\right)=\frac Kt.",
    r"\mathbb E[C_c(t)]=K\frac{N_c(t)}t,\qquad"
    r"\Pr(C_c(t)=0)=\frac{\binom{t-N_c(t)}K}{\binom tK},",
)


def compact(text):
    return re.sub(r"\s+", "", text)


class DisplayMath(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.capture = False
        self.parts = []
        self.blocks = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag == "div" and "arithmatex" in dict(attrs).get("class", "").split():
            if self.capture:
                raise ValueError("Nested display math")
            self.capture = True
            self.parts = []

    def handle_data(self, data):
        if self.capture:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "div" and self.capture:
            self.blocks.append(compact("".join(self.parts)))
            self.capture = False


def verify(html, label, bodies=BODIES):
    blocks = DisplayMath(html).blocks
    for body in bodies:
        expected = r"\[" + compact(body) + r"\]"
        if blocks.count(expected) != 1:
            raise ValueError(f"{label}: expected exactly one display: {expected}")
        print(f"{label}: confirmed built div.arithmatex {expected}")
    return len(bodies)


def self_test():
    valid = "".join(
        '<div class="arithmatex">\\[' + body + '\\]</div>'
        for body in BODIES
    )
    assert verify(valid, "parser positive control") == 2
    bad_inputs = (
        valid.replace('<div class="arithmatex">', "<p>").replace("</div>", "</p>"),
        valid + valid,
        valid.replace(r"\frac{K}{t-1}", r"\frac{K}{t}"),
    )
    for bad in bad_inputs:
        try:
            verify(bad, "parser negative control")
        except ValueError:
            continue
        raise AssertionError("Invalid display accepted")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-dir", type=Path, default=Path("site"))
    args = parser.parse_args()
    self_test()
    for lang, prefix, suffix in (("en", "", ""), ("zh-TW", "zh-TW", ".zh-TW")):
        source = Path("docs") / PAGE / f"index{suffix}.md"
        text = source.read_text(encoding="utf-8")
        if re.search(r"(?m)^\s*\$\s*$", text):
            raise ValueError(f"{source}: lone dollar delimiter")
        html_path = args.site_dir / prefix / PAGE / "index.html"
        verify(html_path.read_text(encoding="utf-8"), lang + ": " + str(html_path))
    print("Verified four reservoir display equations in the built bilingual pages.")
    der_bodies = (
        r"""g_{\mathrm{replay}}=2\alpha(a-z)+\beta(\sigma(a)-1)=\tfrac12-\tfrac{\beta}{2},\quad a=0,\ z=-1,\ \alpha=\tfrac14.""",
        r"""L_{\mathrm{position}}=(2-(-1))^2+(-1-2)^2=18,\qquad L_{\mathrm{class\ ID}}=(2-2)^2+(-1-(-1))^2=0.""",
        r"""L_{\mathrm{DER}}=L_{\mathrm{new}}+\alpha\,\mathbb E_{(x,z)\sim M}\|h_\theta(x)-z\|_2^2.""",
        r"""\operatorname{softmax}(z+c\mathbf 1)=\operatorname{softmax}(z),\qquad \|(z+c\mathbf 1)-z\|_2^2=2c^2.""",
        r"""L_{\mathrm{DER++}}=L_{\mathrm{DER}}+\beta\,\mathbb E_{(x,y,z)\sim M}\operatorname{CE}(y,\operatorname{softmax}(h_\theta(x))).""",
    )
    overview_bodies = (
        r"""\mathrm{ACC}=\frac{1}{T}\sum_{j=1}^{T}R_{T,j},\qquad
\mathrm{BWT}=\frac{1}{T-1}\sum_{j=1}^{T-1}(R_{T,j}-R_{j,j}),\quad T>1.""",
        r"""\tilde g=g-\frac{\min(0,m^\top g)}{\|m\|^2}m,\quad m\ne 0.""",
        r"""L_r=(1-r)L_{\mathrm{new}}+rL_{\mathrm{mem}},\qquad
g_r=(1-r)g_{\mathrm{new}}+rg_{\mathrm{mem}}.""",
        r"""L=-\sum_i[q_i\log p_i+(1-q_i)\log(1-p_i)],\qquad p_i=\sigma(z_i),\qquad \frac{\partial L}{\partial z_i}=p_i-q_i.""",
        r"""p_k=\arg\min_{x\in X\setminus P_{k-1}}\|\mu-N(S_{k-1}+\varphi(x))\|_2.""",
    )
    for lang, prefix, suffix in (("en", "", ""), ("zh-TW", "zh-TW", ".zh-TW")):
        for folder, name, built, bodies in (
            (PAGE, "der", PAGE / "der" / "index.html", der_bodies),
            (PAGE.parent, "index", PAGE.parent / "index.html", overview_bodies),
        ):
            source = Path("docs") / folder / f"{name}{suffix}.md"
            if re.search(r"(?m)^\s*\$\s*$", source.read_text(encoding="utf-8")):
                raise ValueError(f"{source}: lone dollar delimiter")
            html_path = args.site_dir / prefix / built
            verify(html_path.read_text(encoding="utf-8"), lang + ": " + str(html_path), bodies)
    print("Verified ten DER and ten continual-overview display equations in the built bilingual pages.")
    packnet_page = PAGE.parent / "architecture-based"
    packnet_bodies = (
        r"""F_t=pF_{t-1}=F_0p^t.""",
        r"""w_{s+1}=w_s-\eta(0+\lambda w_s)=(1-\eta\lambda)w_s.""",
        r"""m_i^{(t)}=\mathbf 1[1\le a_i\le t],\qquad y_t=\sum_i m_i^{(t)}w_i x_i.""",
        r"""y_A=2-1=1,\qquad y_B=2-1+3=4,\qquad y_C=2-1+3+4=8.""",
    )
    for lang, prefix, suffix in (("en", "", ""), ("zh-TW", "zh-TW", ".zh-TW")):
        source = Path("docs") / packnet_page / f"packnet{suffix}.md"
        if re.search(r"(?m)^\s*\$\s*$", source.read_text(encoding="utf-8")):
            raise ValueError(f"{source}: lone dollar delimiter")
        html_path = args.site_dir / prefix / packnet_page / "packnet" / "index.html"
        verify(html_path.read_text(encoding="utf-8"), lang + ": " + str(html_path), packnet_bodies)
    print("Verified eight PackNet display equations in the built bilingual pages.")

    pnn_bodies = (
        r"""L=\tfrac12(Uh-y)^2,\qquad \frac{\partial L}{\partial U}=(Uh-y)h.""",
        r"""h_i^{(k)}=f\left(W_i^{(k)}h_{i-1}^{(k)}+\sum_{j<k}U_i^{(k:j)}h_{i-1}^{(j)}\right).""",
        r"""N_{\mathrm{own}}=K,\qquad N_{\mathrm{lateral}}=\sum_{k=1}^K(k-1)=\frac{K(K-1)}2,\qquad N_{\mathrm{total}}=\frac{K(K+1)}2.""",
    )
    for lang, prefix, suffix in (("en", "", ""), ("zh-TW", "zh-TW", ".zh-TW")):
        source = Path("docs") / packnet_page / f"progressive-networks{suffix}.md"
        if re.search(r"(?m)^\s*\$\s*$", source.read_text(encoding="utf-8")):
            raise ValueError(f"{source}: lone dollar delimiter")
        html_path = args.site_dir / prefix / packnet_page / "progressive-networks" / "index.html"
        verify(html_path.read_text(encoding="utf-8"), lang + ": " + str(html_path), pnn_bodies)
    print("Verified six progressive-network display equations in the built bilingual pages.")

    den_bodies = (
        r"""P_\kappa(v)=\begin{cases}(1-\kappa/\|v\|_2)v,&\|v\|_2>\kappa,\\0,&\|v\|_2\le\kappa.\end{cases}""",
        r"""L_t>\tau\ \Longrightarrow\ \text{expand capacity}.""",
        r"""\rho_i^t=\|w_i^t-w_i^{t-1}\|_2,\qquad \rho_i^t>\sigma\ \Longrightarrow\ \text{duplicate unit }i.""",
    )
    for lang, prefix, suffix in (("en", "", ""), ("zh-TW", "zh-TW", ".zh-TW")):
        source = Path("docs") / packnet_page / f"dynamically-expandable-networks{suffix}.md"
        if re.search(r"(?m)^\s*\$\s*$", source.read_text(encoding="utf-8")):
            raise ValueError(f"{source}: lone dollar delimiter")
        html_path = args.site_dir / prefix / packnet_page / "dynamically-expandable-networks" / "index.html"
        verify(html_path.read_text(encoding="utf-8"), lang + ": " + str(html_path), den_bodies)
    print("Verified six DEN display equations in the built bilingual pages.")


if __name__ == "__main__":
    main()
