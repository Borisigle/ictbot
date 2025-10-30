const path = require("path");
const dotenv = require("dotenv");

const envCandidates = [
  path.resolve(__dirname, "../.env"),
  path.resolve(__dirname, ".env"),
  path.resolve(process.cwd(), ".env"),
];

for (const candidate of envCandidates) {
  dotenv.config({ path: candidate });
}

/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  env: {
    NEXT_PUBLIC_BINANCE_BASE_URL: process.env.NEXT_PUBLIC_BINANCE_BASE_URL,
  },
};

module.exports = nextConfig;
