import type { Metadata } from "next";
import "./globals.css";

export const viewport = { themeColor: "#faf9f7", colorScheme: "light" as const };

const SITE = "https://project-eun.vercel.app";

export const metadata: Metadata = {
  title: "은평구시설관리공단 기관변천사",
  description:
    "주차장, 체육시설, 공공시설 관리를 넘어 구민의 일상을 함께한 20년의 발자취 — 연혁 24건·5단계·역대 이사장을 스크롤 서사로 읽는 인터랙티브 사이트.",
  metadataBase: new URL(SITE),
  alternates: { canonical: "/" },
  openGraph: {
    title: "은평구시설관리공단 기관변천사",
    description:
      "주차장·체육시설·공공시설 관리를 넘어 구민의 일상을 함께한 20년의 발자취 — 인터랙티브 기관변천사",
    url: SITE,
    siteName: "은평구시설관리공단 기관변천사",
    type: "website",
    images: [{ url: "/assets/og.jpg", width: 1200, height: 630, alt: "은평구시설관리공단 기관변천사" }],
  },
  twitter: {
    card: "summary_large_image",
    title: "은평구시설관리공단 기관변천사",
    description: "20년의 연혁 24건을 스크롤 서사로 읽는 인터랙티브 사이트.",
    images: ["/assets/og.jpg"],
  },
  robots: { index: true, follow: true },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="ko" className="antialiased">
      <head>
        <link rel="preload" href="/fonts/pretendard-var.woff2" as="font" type="font/woff2" crossOrigin="anonymous" />
        <link rel="preload" href="/fonts/noto-serif-kr-var.woff2" as="font" type="font/woff2" crossOrigin="anonymous" />
      </head>
      <body>{children}</body>
    </html>
  );
}
