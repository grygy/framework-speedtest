import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Next.js Speed Test App',
  description: 'Performance testing application built with Next.js',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
