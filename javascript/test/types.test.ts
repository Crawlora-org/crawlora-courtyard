import { CourtyardClient } from "../src/index.js";

const client = new CourtyardClient({ apiKey: "test-key" });
void client.asset({"proof_of_integrity": "sample"});
void client.request("courtyard-asset", {"proof_of_integrity": "sample"});
const streamResponse: Promise<Response> = client.request("courtyard-asset", {"proof_of_integrity": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("courtyard-asset", {"proof_of_integrity": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.asset({"proof_of_integrity": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("courtyard-asset", {"proof_of_integrity": "sample", "view": "product"}, { responseType: "text" });
const rawText: Promise<string> = client.request("courtyard-asset", {"proof_of_integrity": "sample"}, { responseType: "text" });
void rawText;


void client.events();
void client.request("courtyard-events");
// @ts-expect-error The selected operation requires its documented params.
void client.asset();
