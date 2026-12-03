// News-image entry (Node 22, standard library only): the image beside this
// file is the entry, and this program copies it to /output/entry.png.
// The gate takes a whole PNG or JPEG of at most 1 MiB and 1024 by 1024
// pixels; this program checks those limits on stderr before it copies,
// so a local run shows a problem before submission.
//
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from "node:fs";
import { closeSync, fstatSync, openSync, readSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);

for (const line of pictureRefusals(src, { max_bytes: 1048576, max_width: 1024, max_height: 1024 })) {
  console.error(line);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));

// ---- gate-limit check: each limit the picture is past, one line each ----

function pictureRefusals(file, limits) {
  const fd = openSync(file, "r");
  let bytes;
  let head;
  try {
    bytes = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(bytes, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const name = file.pathname.slice(file.pathname.lastIndexOf("/") + 1);
  const size = pictureSize(head);
  const found = [];
  if (bytes > limits.max_bytes) {
    found.push(`picture cap: ${name} is ${bytes.toLocaleString("en-US")} bytes (max ${limits.max_bytes.toLocaleString("en-US")})`);
  }
  if (size === null) {
    found.push(`picture: ${name} is neither a PNG nor a JPEG whose size can be read`);
  } else if (size.width > limits.max_width || size.height > limits.max_height) {
    found.push(`picture cap: ${name} is ${size.width}x${size.height} pixels (max ${limits.max_width}x${limits.max_height})`);
  }
  if (found.length === 0) return [];
  return [
    `main.ts: copied ${name} (${bytes.toLocaleString("en-US")} bytes, ${size ? `${size.width}x${size.height} pixels` : "unknown size"}), but the gate refuses it:`,
    ...found.map((line) => `  ${line}`),
  ];
}

// A PNG's width and height in pixels from its IHDR header, or null.
function pictureSize(b) {
  const png = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const u32 = (at) => ((b[at] << 24) | (b[at + 1] << 16) | (b[at + 2] << 8) | b[at + 3]) >>> 0;
  if (b.length >= 24 && png.every((v, i) => b[i] === v) && String.fromCharCode(...b.subarray(12, 16)) === "IHDR") {
    return { width: u32(16), height: u32(20) };
  }
  return null;
}
