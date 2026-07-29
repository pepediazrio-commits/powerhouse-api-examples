const apiKey = process.env.POWERHOUSE_API_KEY;
const baseUrl =
  process.env.POWERHOUSE_API_BASE_URL ??
  "https://www.powerhouseaffiliates.com/api/v1";

if (!apiKey) {
  throw new Error("Set POWERHOUSE_API_KEY in your server environment");
}

const url = new URL(`${baseUrl}/picks`);
url.search = new URLSearchParams({
  sport: "Soccer",
  status: "upcoming",
  limit: "10",
}).toString();

const response = await fetch(url, {
  headers: {
    Accept: "application/json",
    Authorization: `Bearer ${apiKey}`,
  },
});

const body = await response.json();

if (!response.ok) {
  const code = body.error?.code ?? response.status;
  const message = body.error?.message ?? "Request failed";
  throw new Error(`${code}: ${message}`);
}

console.log(JSON.stringify(body.data, null, 2));
console.error(`Request ID: ${body.requestId}`);
console.error(`Next cursor: ${body.page.nextCursor ?? "none"}`);
