import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class NASCARClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-nascar-js/0.1.0" });
    this["liveFeed"] = (...args) => this.request("nascar-live-feed", ...args);
    this["livePoints"] = (...args) => this.request("nascar-live-points", ...args);
    this["lapAverages"] = (...args) => this.request("nascar-lap-averages", ...args);
    this["lapNotes"] = (...args) => this.request("nascar-lap-notes", ...args);
    this["lapTimes"] = (...args) => this.request("nascar-lap-times", ...args);
    this["raceLiveFeed"] = (...args) => this.request("nascar-race-live-feed", ...args);
    this["loopData"] = (...args) => this.request("nascar-loop-data", ...args);
    this["pitStops"] = (...args) => this.request("nascar-pit-stops", ...args);
    this["races"] = (...args) => this.request("nascar-races", ...args);
    this["seasonRaces"] = (...args) => this.request("nascar-season-races", ...args);
    this["schedule"] = (...args) => this.request("nascar-schedule", ...args);
    this["series"] = (...args) => this.request("nascar-series", ...args);
    this["driverStandings"] = (...args) => this.request("nascar-driver-standings", ...args);
    this["finalDriverStandings"] = (...args) => this.request("nascar-final-driver-standings", ...args);
    this["manufacturerStandings"] = (...args) => this.request("nascar-manufacturer-standings", ...args);
    this["ownerStandings"] = (...args) => this.request("nascar-owner-standings", ...args);
    this["tracks"] = (...args) => this.request("nascar-tracks", ...args);
    this["raceWeekend"] = (...args) => this.request("nascar-race-weekend", ...args);
  }
}

export { NASCARClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default NASCARClient;
