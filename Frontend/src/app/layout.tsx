import { ReactNode } from 'react';
import '../globals.css';
import '../theme.css';
import  ThemeProvider  from '@/hooks/useTheme';

export const metadata = {
  title: 'Creator Commerce Platform',
  description: 'Livestream digital goods marketplace',
};

export default function RootLayout({
  children,
}: {
  children: ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
        <style>{`
          html {
            color-scheme: light dark;
          }
          html.dark {
            color-scheme: dark;
          }
        `}</style>
      </head>
      <body>
        <ThemeProvider>
          {children}
        </ThemeProvider>
      </body>
    </html>
  );
}
