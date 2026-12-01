// Generate a public configuration file; never put secrets here.
const fs = require("node:fs");
const value = process.env.PUBLIC_AI_API_URL || "";
if (value && !/^https:\/\/[a-zA-Z0-9.-]+(?::\d+)?$/.test(value)) {
  throw new Error("PUBLIC_AI_API_URL must be an HTTPS origin without a path");
}
fs.writeFileSync("config.js", "window.AI_API_URL = " + JSON.stringify(value) + ";\n");
if (!fs.existsSync("index.html")) throw new Error("Missing index.html");
