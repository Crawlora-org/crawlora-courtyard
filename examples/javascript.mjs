import { CourtyardClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CourtyardClient({ apiKey });

  const recentlyListed = await client.recentlyListed({ limit: 3 });
  console.log("recentlyListed", recentlyListed);
  const marketSearch = await client.marketSearch({ body: {"q": "Pikachu", "page_size": 24} });
  console.log("marketSearch", marketSearch);
