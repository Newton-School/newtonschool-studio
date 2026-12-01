import type { MetadataRoute } from "next";
import { getAllCaseStudies } from "@/lib/case-studies";

// The site is a static export, so the sitemap must be built as a file.
export const dynamic = "force-static";

const site = "https://newtonschool-studio.newtonschool.co";

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    { url: `${site}/` },
    { url: `${site}/ecosystem/` },
    ...getAllCaseStudies().map((study) => ({ url: `${site}/work/${study.slug}/`, ...(study.updated ? { lastModified: study.updated } : {}) })),
  ];
}
