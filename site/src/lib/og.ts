/** Social preview shared by every page. Image source: og/og.html. */
export const OG_BASE = {
  type: "website" as const,
  siteName: "Bonaventure — Opera Omnia",
  url: "./",
  images: [
    {
      url: "/og.png",
      width: 1200,
      height: 630,
      alt: "St. Bonaventure, Opera Omnia, in English and Latin side by side",
    },
  ],
};
