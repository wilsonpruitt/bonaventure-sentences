import type { Metadata } from "next";
import Link from "next/link";
import {
  EB_Garamond,
  Cormorant_Garamond,
  Cinzel,
  Cinzel_Decorative,
} from "next/font/google";
import { Illumination } from "@/components/decorations";
import { META_DESCRIPTION, SupportAppeal, SUPPORT_TIERS } from "@/components/site-copy";
import "./globals.css";

// next/font self-hosts these at build time — zero CLS, no external request.
const ebGaramond = EB_Garamond({
  subsets: ["latin"],
  weight: ["400", "500", "600"],
  style: ["normal", "italic"],
  variable: "--font-eb-garamond",
  display: "swap",
});

const cormorantGaramond = Cormorant_Garamond({
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  style: ["normal", "italic"],
  variable: "--font-cormorant-garamond",
  display: "swap",
});

const cinzel = Cinzel({
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-cinzel",
  display: "swap",
});

const cinzelDecorative = Cinzel_Decorative({
  subsets: ["latin"],
  weight: ["400", "700"],
  variable: "--font-cinzel-decorative",
  display: "swap",
});

export const metadata: Metadata = {
  title: "Bonaventure — Opera Omnia",
  description: META_DESCRIPTION,
  metadataBase: new URL("https://bonaventure.wrootpress.com"),
  // Social preview. A page that sets no openGraph of its own keeps these, with its own title
  // and address filled in. Image source: og/og.html.
  openGraph: {
    type: "website",
    siteName: "Bonaventure — Opera Omnia",
    url: "./",
    images: [{ url: "/og.png", width: 1200, height: 630, alt: "St. Bonaventure, Opera Omnia, in English and Latin side by side" }],
  },
  twitter: { card: "summary_large_image", images: ["/og.png"] },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  const fontVars = `${ebGaramond.variable} ${cormorantGaramond.variable} ${cinzel.variable} ${cinzelDecorative.variable}`;
  return (
    <html lang="en" className={fontVars}>
      <body>
        <header className="site-header">
          <div className="header-inner">
            <Link href="/" style={{ display: "flex", alignItems: "center", gap: "1rem" }}>
              <Illumination size={54} />
              <div>
                <h1 className="header-title">Bonaventure</h1>
                <p className="header-subtitle">Opera Omnia</p>
              </div>
            </Link>
          </div>
          <nav className="site-nav">
            <Link href="/">Home</Link>
            <Link href="/browse">Browse</Link>
            <Link href="/scripture">Scripture</Link>
            <Link href="/authorities">Authorities</Link>
            <Link href="/search">Search</Link>
            <Link href="/progress">Progress</Link>
            <Link href="/about">About</Link>
          </nav>
        </header>

        <main className="main-content">{children}</main>

        <section className="site-support">
          <h2>Support the Translation</h2>
          <SupportAppeal />
          <div className="support-tiers">
            {SUPPORT_TIERS.map((t) => (
              <a key={t.href} href={t.href} target="_blank" rel="noopener">
                {t.label}
              </a>
            ))}
          </div>
          <p className="support-fine">
            Everything stays free regardless. Wroot Press is a small independent press &mdash; an
            imprint of Wroot Labs LLC, not a charity. Contributions aren&apos;t tax-deductible;
            they buy compute.
          </p>
        </section>

        <footer className="site-footer">
          <p style={{ marginBottom: "0.25rem" }}>The Bonaventure Opera Omnia Translation Project</p>
          <p style={{ fontSize: "11px", opacity: 0.7 }}>
            Quaracchi Edition (1882) &middot; Working Draft &middot; MMXXVI
          </p>
          {/* Rights line — the Quaracchi Latin is public domain; what is licensed
              is our English, apparatus, and encoding. Keep in sync with LICENSE. */}
          <p
            style={{
              fontSize: "11px",
              opacity: 0.7,
              maxWidth: "44rem",
              margin: "0.6rem auto 0",
              lineHeight: 1.7,
            }}
          >
            The Quaracchi Latin is public domain. The English translation, notes, and
            structured text are &copy; 2026 Wilson Pruitt, licensed{" "}
            <a href="/rights">CC BY-NC 4.0</a> &mdash; free to share and build on, not to
            sell. <a href="/rights">Commercial use, ask.</a>
          </p>
        </footer>
        <script defer src="/_vercel/insights/script.js"></script><script defer src="https://wrootpress.com/shelves.js"></script>
      </body>
    </html>
  );
}
