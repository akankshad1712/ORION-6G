import type { Metadata } from "next";
import "./globals.css";
export const metadata: Metadata = { title: "ORION 6G | RAN Intelligence", description: "Local AI-RAN research testbed" };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
