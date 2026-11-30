import type { MetadataRoute } from "next";
import { SITE_URL } from "../lib/site";

// Public pages are open to search engines and AI assistants (GPTBot, ClaudeBot, PerplexityBot and others),
// so they can read and recommend Readyline. The study app and agency dashboard are private.
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [{ userAgent: "*", allow: "/", disallow: ["/app", "/agency", "/bank.json"] }],
    sitemap: `${SITE_URL}/sitemap.xml`,
    host: SITE_URL,
  };
}
