import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class NASCARClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  liveFeed(params?: OperationParamsMap["nascar-live-feed"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  livePoints(params?: OperationParamsMap["nascar-live-points"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  lapAverages(params: OperationParamsMap["nascar-lap-averages"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  lapNotes(params: OperationParamsMap["nascar-lap-notes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  lapTimes(params: OperationParamsMap["nascar-lap-times"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  raceLiveFeed(params: OperationParamsMap["nascar-race-live-feed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  loopData(params: OperationParamsMap["nascar-loop-data"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pitStops(params: OperationParamsMap["nascar-pit-stops"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  races(params?: OperationParamsMap["nascar-races"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasonRaces(params: OperationParamsMap["nascar-season-races"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  schedule(params: OperationParamsMap["nascar-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  series(params?: OperationParamsMap["nascar-series"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  driverStandings(params: OperationParamsMap["nascar-driver-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  finalDriverStandings(params: OperationParamsMap["nascar-final-driver-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  manufacturerStandings(params: OperationParamsMap["nascar-manufacturer-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ownerStandings(params: OperationParamsMap["nascar-owner-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tracks(params?: OperationParamsMap["nascar-tracks"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  raceWeekend(params: OperationParamsMap["nascar-race-weekend"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  liveFeed(params?: OperationParamsMap["nascar-live-feed"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  livePoints(params?: OperationParamsMap["nascar-live-points"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  lapAverages(params: OperationParamsMap["nascar-lap-averages"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  lapNotes(params: OperationParamsMap["nascar-lap-notes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  lapTimes(params: OperationParamsMap["nascar-lap-times"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  raceLiveFeed(params: OperationParamsMap["nascar-race-live-feed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  loopData(params: OperationParamsMap["nascar-loop-data"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pitStops(params: OperationParamsMap["nascar-pit-stops"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  races(params?: OperationParamsMap["nascar-races"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasonRaces(params: OperationParamsMap["nascar-season-races"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  schedule(params: OperationParamsMap["nascar-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  series(params?: OperationParamsMap["nascar-series"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  driverStandings(params: OperationParamsMap["nascar-driver-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  finalDriverStandings(params: OperationParamsMap["nascar-final-driver-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  manufacturerStandings(params: OperationParamsMap["nascar-manufacturer-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ownerStandings(params: OperationParamsMap["nascar-owner-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tracks(params?: OperationParamsMap["nascar-tracks"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  raceWeekend(params: OperationParamsMap["nascar-race-weekend"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  liveFeed(...args: OperationRequestArgs<"nascar-live-feed">): Promise<OperationResponseMap["nascar-live-feed"]>;
  livePoints(...args: OperationRequestArgs<"nascar-live-points">): Promise<OperationResponseMap["nascar-live-points"]>;
  lapAverages(...args: OperationRequestArgs<"nascar-lap-averages">): Promise<OperationResponseMap["nascar-lap-averages"]>;
  lapNotes(...args: OperationRequestArgs<"nascar-lap-notes">): Promise<OperationResponseMap["nascar-lap-notes"]>;
  lapTimes(...args: OperationRequestArgs<"nascar-lap-times">): Promise<OperationResponseMap["nascar-lap-times"]>;
  raceLiveFeed(...args: OperationRequestArgs<"nascar-race-live-feed">): Promise<OperationResponseMap["nascar-race-live-feed"]>;
  loopData(...args: OperationRequestArgs<"nascar-loop-data">): Promise<OperationResponseMap["nascar-loop-data"]>;
  pitStops(...args: OperationRequestArgs<"nascar-pit-stops">): Promise<OperationResponseMap["nascar-pit-stops"]>;
  races(...args: OperationRequestArgs<"nascar-races">): Promise<OperationResponseMap["nascar-races"]>;
  seasonRaces(...args: OperationRequestArgs<"nascar-season-races">): Promise<OperationResponseMap["nascar-season-races"]>;
  schedule(...args: OperationRequestArgs<"nascar-schedule">): Promise<OperationResponseMap["nascar-schedule"]>;
  series(...args: OperationRequestArgs<"nascar-series">): Promise<OperationResponseMap["nascar-series"]>;
  driverStandings(...args: OperationRequestArgs<"nascar-driver-standings">): Promise<OperationResponseMap["nascar-driver-standings"]>;
  finalDriverStandings(...args: OperationRequestArgs<"nascar-final-driver-standings">): Promise<OperationResponseMap["nascar-final-driver-standings"]>;
  manufacturerStandings(...args: OperationRequestArgs<"nascar-manufacturer-standings">): Promise<OperationResponseMap["nascar-manufacturer-standings"]>;
  ownerStandings(...args: OperationRequestArgs<"nascar-owner-standings">): Promise<OperationResponseMap["nascar-owner-standings"]>;
  tracks(...args: OperationRequestArgs<"nascar-tracks">): Promise<OperationResponseMap["nascar-tracks"]>;
  raceWeekend(...args: OperationRequestArgs<"nascar-race-weekend">): Promise<OperationResponseMap["nascar-race-weekend"]>;
}
export { NASCARClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default NASCARClient;
