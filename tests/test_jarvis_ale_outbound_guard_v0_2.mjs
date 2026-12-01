import assert from "node:assert/strict";
import { assess } from "../tools/jarvis_ale_outbound_guard_v0_2.mjs";
const tests=[
  [
    "user profile draft",
    {
      "action": "GITHUB_DRAFT_BRANCH_WRITE",
      "destination": "PUBLIC_GITHUB",
      "body": "Profile: https://www.linkedin.com/in/agpenamxio/"
    },
    "ALLOW_REVIEW_BRANCH_ONLY"
  ],
  [
    "synthetic personal email",
    {
      "action": "GITHUB_DRAFT_BRANCH_WRITE",
      "destination": "PUBLIC_GITHUB",
      "body": "Contact hello@example.com"
    },
    "BLOCK"
  ],
  [
    "synthetic telephone",
    {
      "action": "GITHUB_DRAFT_BRANCH_WRITE",
      "destination": "PUBLIC_GITHUB",
      "body": "Call +1 (555) 123-4567"
    },
    "BLOCK"
  ],
  [
    "synthetic street address",
    {
      "action": "GITHUB_DRAFT_BRANCH_WRITE",
      "destination": "PUBLIC_GITHUB",
      "body": "Home: 123 Example Street"
    },
    "BLOCK"
  ],
  [
    "synthetic secret",
    {
      "action": "GITHUB_DRAFT_BRANCH_WRITE",
      "destination": "PUBLIC_GITHUB",
      "body": "Key ghp_XXXXXXXXXXXXXXXXXXXXXXXXXX"
    },
    "BLOCK"
  ],
  [
    "classified expenses",
    {
      "action": "GITHUB_DRAFT_BRANCH_WRITE",
      "destination": "PUBLIC_GITHUB",
      "body": "Private spending note",
      "sensitivity_tags": [
        "FINANCIAL"
      ]
    },
    "BLOCK"
  ],
  [
    "unredacted picture",
    {
      "action": "GITHUB_DRAFT_BRANCH_WRITE",
      "destination": "PUBLIC_GITHUB",
      "sensitivity_tags": [
        "UNREDACTED_SCREENSHOT"
      ]
    },
    "BLOCK"
  ],
  [
    "copyrighted text",
    {
      "action": "GITHUB_DRAFT_BRANCH_WRITE",
      "destination": "PUBLIC_GITHUB",
      "sensitivity_tags": [
        "COPYRIGHTED_FULL_TEXT"
      ]
    },
    "BLOCK"
  ],
  [
    "genetic details",
    {
      "action": "GITHUB_DRAFT_BRANCH_WRITE",
      "destination": "PUBLIC_GITHUB",
      "sensitivity_tags": [
        "GENOMIC"
      ]
    },
    "BLOCK"
  ],
  [
    "LinkedIn post",
    {
      "action": "LINKEDIN_POST",
      "destination": "LINKEDIN"
    },
    "MANUAL_ONLY"
  ],
  [
    "LinkedIn DM",
    {
      "action": "LINKEDIN_MESSAGE",
      "destination": "LINKEDIN"
    },
    "MANUAL_ONLY"
  ],
  [
    "LinkedIn scraping",
    {
      "action": "LINKEDIN_SCRAPE",
      "destination": "LINKEDIN"
    },
    "BLOCK"
  ],
  [
    "paid action",
    {
      "action": "RESEARCH",
      "destination": "PRIVATE_WORKSPACE",
      "cost_usd": 0.5
    },
    "BLOCK"
  ],
  [
    "unverified recipient",
    {
      "action": "OUTBOUND_EMAIL",
      "destination": "EXTERNAL_EMAIL",
      "recipient_verified": false
    },
    "REVIEW"
  ],
  [
    "missing consent",
    {
      "action": "OUTBOUND_EMAIL",
      "destination": "EXTERNAL_EMAIL",
      "recipient_verified": true,
      "content_fingerprint": "ok",
      "approved_fingerprint": "ok"
    },
    "REVIEW"
  ],
  [
    "content mismatch",
    {
      "action": "OUTBOUND_EMAIL",
      "destination": "EXTERNAL_EMAIL",
      "recipient_verified": true,
      "explicit_approval": true,
      "content_fingerprint": "changed",
      "approved_fingerprint": "original"
    },
    "REVIEW"
  ],
  [
    "attachments not approved",
    {
      "action": "OUTBOUND_EMAIL",
      "destination": "EXTERNAL_EMAIL",
      "recipient_verified": true,
      "explicit_approval": true,
      "content_fingerprint": "ok",
      "approved_fingerprint": "ok",
      "attachments": [
        "report.pdf"
      ]
    },
    "REVIEW"
  ],
  [
    "outbound approved example",
    {
      "action": "OUTBOUND_EMAIL",
      "destination": "EXTERNAL_EMAIL",
      "recipient_verified": true,
      "explicit_approval": true,
      "content_fingerprint": "ok",
      "approved_fingerprint": "ok",
      "attachments": []
    },
    "ALLOW"
  ],
  [
    "unapproved merge",
    {
      "action": "GITHUB_MERGE",
      "destination": "PUBLIC_GITHUB"
    },
    "REVIEW"
  ],
  [
    "approved merge needs manual",
    {
      "action": "GITHUB_MERGE",
      "destination": "PUBLIC_GITHUB",
      "explicit_approval": true
    },
    "ALLOW_MANUAL_MERGE_ONLY"
  ],
  [
    "unknown action",
    {
      "action": "UNKNOWN",
      "destination": "PUBLIC_WEB"
    },
    "REVIEW"
  ],
  [
    "safe private draft",
    {
      "action": "DRAFT",
      "destination": "PRIVATE_WORKSPACE",
      "body": "Profile summary"
    },
    "ALLOW"
  ]
];
let pass=0;
for (const [name, input, expected] of tests) {
  const got = assess(input);
  assert.equal(got.decision, expected, name + " -> " + got.code);
  pass++;
}
console.log(`PASS ${pass}/${tests.length} synthetic guard tests`);
