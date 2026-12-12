import { geolocation, next } from "@vercel/functions";

// Country is a fallback for the on-page suggestion. The response is never redirected.
export default function proxy(request) {
  const country = String(geolocation(request).country || "").toUpperCase();
  if (!/^[A-Z]{2}$/.test(country)) return next();
  const secure = new URL(request.url).protocol === "https:" ? "; Secure" : "";
  return next({
    headers: {
      "set-cookie": `ptc_country=${country}; Path=/; Max-Age=86400; SameSite=Lax${secure}`,
    },
  });
}
