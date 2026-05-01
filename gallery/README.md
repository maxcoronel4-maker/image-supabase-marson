# YOLO Gallery - Next.js Web App

Real-time gallery of images captured by ESP32 camera connected to Raspberry Pi, processed by Python, and stored in Supabase.

## Setup

### 1. Install Dependencies
```bash
npm install
```

### 2. Environment Variables
Already configured in `.env.local` with your Supabase credentials.

### 3. Run Development Server
```bash
npm run dev
```

Visit `http://localhost:3000` in your browser.

## Architecture

```
ESP32 Camera (RPi)
    ↓
Python main.py (capture + upload to Supabase)
    ↓
Supabase Storage (images) + Database (detections)
    ↓
Next.js Gallery (real-time display)
```

## Features

✅ Real-time gallery updates (auto-refresh every 5 seconds)
✅ Responsive grid layout (1-4 columns based on screen size)
✅ Image hover effects with timestamp display
✅ Direct integration with Supabase
✅ TypeScript support
✅ Tailwind CSS styling

## Deployment

### Local Network (Raspberry Pi)
```bash
npm run build
npm start
# Access from other devices: http://<your-rpi-ip>:3000
```

### Vercel (Cloud)
```bash
npm install -g vercel
vercel
```

Then add Supabase env vars in Vercel dashboard.

## Troubleshooting

- **Images not loading**: Check Supabase credentials in `.env.local`
- **Connection refused**: Ensure Supabase URL is correct
- **Build errors**: Run `npm install` again and clear `.next/` folder

---

**Made for real-time ESP32 + RPi + Supabase + Next.js pipeline** 📸
