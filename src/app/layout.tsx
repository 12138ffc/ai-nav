import type { Metadata } from "next"
import { SITE_NAME, SITE_DESC } from "@/lib/data"
import "./globals.css"

export const metadata: Metadata = {
  title: `${SITE_NAME} · 搜AI，这一个就够了`,
  description: SITE_DESC,
  keywords: "AI, 大模型, ChatGPT, GPT, 文心一言, 通义千问, Claude, Gemini, AI导航, 人工智能, 全球AI模型",
  openGraph: {
    title: SITE_NAME,
    description: SITE_DESC,
    type: "website",
  },
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="zh-CN">
      <body className="min-h-screen bg-background antialiased">
        {children}
      </body>
    </html>
  )
}
