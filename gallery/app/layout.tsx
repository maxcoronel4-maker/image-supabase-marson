import type { Metadata } from 'next';
import { Gallery } from './components/Gallery';
import './globals.css';

export const metadata: Metadata = {
  title: 'YOLO Camera Gallery',
  description: 'Real-time gallery of captured images from ESP32 camera',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-gray-50">
        <Gallery />
      </body>
    </html>
  );
}
