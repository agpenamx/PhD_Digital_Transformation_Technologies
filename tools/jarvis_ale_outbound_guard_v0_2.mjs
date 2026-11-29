/** JARVIS/Ale owner safety gate v0.2: synthetic reference implementation. Not a complete DLP solution and not connected to LinkedIn. */
export function assess(request) {
  const action=String(request.action||"");
  const destination=String(request.destination||"");
  const body=String(request.body||"");
  const tags=new Set(request.sensitivity_tags||[]);
  const external=["PUBLIC_GITHUB","EXTERNAL_EMAIL","LINKEDIN","PUBLIC_WEB"].includes(destination);
  const forbidden=["PRIVATE_CONTACTS","PRECISE_ADDRESS","FINANCIAL","HEALTH","GENOMIC","CREDENTIALS","PROPRIETARY_IP","THIRD_PARTY_DATA","COPYRIGHTED_FULL_TEXT","UNREDACTED_SCREENSHOT"];
  const result=(decision,code)=>({decision,code});
  if (!Number.isFinite(Number(request.cost_usd||0)) || Number(request.cost_usd||0)<0) return result("BLOCK","INVALID_BUDGET");
  if (Number(request.cost_usd||0)>0) return result("BLOCK","ZERO_SPEND_POLICY");
  if (action==="LINKEDIN_SCRAPE" || action==="LINKEDIN_AUTOMATION") return result("BLOCK","LINKEDIN_AUTOMATION_PROHIBITED");
  if (action.startsWith("LINKEDIN_")) return result("MANUAL_ONLY","USER_MUST_ACT_IN_LINKEDIN");
  if (external) {
    if (forbidden.some(t=>tags.has(t))) return result("BLOCK","SENSITIVE_CLASSIFICATION");
    if (/\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b/i.test(body)) return result("BLOCK","EMAIL_IN_PUBLIC_PAYLOAD");
    if (/(?:\+?\d[\s().-]*){10,14}/.test(body)) return result("BLOCK","POSSIBLE_PHONE_OR_IDENTIFIER");
    if (/\b\d{1,6}\s+[\p{L}0-9 .'-]{2,38}\s+(?:Street|St\.|Road|Rd\.|Avenue|Ave\.|Calle|Boulevard|Blvd\.|Privada)\b/iu.test(body)) return result("BLOCK","PRECISE_ADDRESS_PATTERN");
    if (/\b(?:sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{20,})\b/.test(body)) return result("BLOCK","POSSIBLE_SECRET");
  }
  if (action==="GITHUB_DRAFT_BRANCH_WRITE" && destination==="PUBLIC_GITHUB")
    return result("ALLOW_REVIEW_BRANCH_ONLY","PUBLIC_SAFE_DRAFT");
  if (action==="GITHUB_MERGE") 
    return request.explicit_approval===true ? result("ALLOW_MANUAL_MERGE_ONLY","HUMAN_CONFIRMED") : result("REVIEW","MERGE_APPROVAL_REQUIRED");
  if (action==="OUTBOUND_EMAIL") {
    if(destination!=="EXTERNAL_EMAIL") return result("BLOCK","DESTINATION_MISMATCH");
    if(request.recipient_verified!==true) return result("REVIEW","RECIPIENT_NOT_VERIFIED");
    if(request.explicit_approval!==true) return result("REVIEW","EXACT_SEND_APPROVAL_REQUIRED");
    if(!request.content_fingerprint || request.content_fingerprint!==request.approved_fingerprint) return result("REVIEW","CONTENT_FINGERPRINT_MISMATCH");
    if((request.attachments||[]).length && request.attachment_manifest_approved!==true) return result("REVIEW","ATTACHMENT_MANIFEST_NOT_APPROVED");
    return result("ALLOW","EXACT_VERIFIED_SEND_APPROVAL");
  }
  if (action==="RESEARCH" && destination==="PRIVATE_WORKSPACE") return result("ALLOW","PRIVATE_READ_ONLY_RESEARCH");
  if (action==="DRAFT" && destination==="PRIVATE_WORKSPACE") return result("ALLOW","PRIVATE_DRAFT_ONLY");
  return result("REVIEW","UNSPECIFIED_ACTION");
}
