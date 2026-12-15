import { NASCARClient } from "../src/index.js";

const client = new NASCARClient({ apiKey: "test-key" });
void client.lapAverages({"season": 1, "series": 1, "race": 1});
void client.request("nascar-lap-averages", {"season": 1, "series": 1, "race": 1});
const streamResponse: Promise<Response> = client.request("nascar-lap-averages", {"season": 1, "series": 1, "race": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("nascar-lap-averages", {"season": 1, "series": 1, "race": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.lapAverages({"season": 1, "series": 1, "race": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("nascar-lap-averages", {"season": 1, "series": 1, "race": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("nascar-lap-averages", {"season": 1, "series": 1, "race": 1}, { responseType: "text" });
void rawText;


void client.liveFeed();
void client.request("nascar-live-feed");
// @ts-expect-error The selected operation requires its documented params.
void client.lapAverages();
