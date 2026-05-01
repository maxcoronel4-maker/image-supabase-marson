/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    domains: ['dftrnnebkgggpiizcylc.supabase.co'],
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 'dftrnnebkgggpiizcylc.supabase.co',
        pathname: '/storage/v1/object/public/**',
      },
    ],
  },
  async rewrites() {
    return [
      {
        source: '/favicon.ico',
        destination: '/favicon.svg',
      },
    ];
  },
  eslint: {
    ignoreDuringBuilds: true,
  },
};

module.exports = nextConfig;
