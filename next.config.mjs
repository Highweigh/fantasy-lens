/** @type {import('next').NextConfig} */
const basePath = process.env.FANTASY_LENS_BASE_PATH ?? "";

const nextConfig = {
  reactStrictMode: true,
  output: "export",
  trailingSlash: true,
  basePath,
  assetPrefix: basePath ? `${basePath}/` : "",
};

export default nextConfig;
