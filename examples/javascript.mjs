import { NASCARClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new NASCARClient({ apiKey });

  const tracks = await client.tracks({  });
  console.log("tracks", tracks);
  const seasonRaces = await client.seasonRaces({ season: 2025 });
  console.log("seasonRaces", seasonRaces);
