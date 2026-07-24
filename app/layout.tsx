import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Fantasy Lens — Yahoo Fantasy Football Intelligence",
  description:
    "A read-only fantasy football analytics and Discord assistant, currently in development.",
  openGraph: {
    title: "Fantasy Lens",
    description:
      "Read-only league context, matchup signals, and clear fantasy football briefings.",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
