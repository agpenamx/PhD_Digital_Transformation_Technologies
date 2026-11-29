import copy
import hashlib
import importlib.util
import unittest
from pathlib import Path
path=Path(__file__).resolve().parents[1] / 'tools' / 'outreach_safety_gate_v0_1.py'
spec=importlib.util.spec_from_file_location('jarvis_gate', path)
gate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


def ready():
    body='Request appropriate review channel for a public-methods AI safety research brief.'
    return {'target':'xAI', 'recipient':'safety@x.ai','verified_official_channel':True,
        'channel_source_url':'https://x.ai/contact','purpose':'research routing','body':body,
        'human_approval':{'explicit':True,'reviewed_at':'2026-11-29','reviewed_message':True},
        'approved_recipient':'safety@x.ai','approved_body_sha256':gate.sha256_utf8(body),
        'attachments':[], 'approved_attachment_hashes':[], 'has_proprietary_ip':False,
        'material_flags':{},'spending_usd':0, 'approved_spending_usd':0,
        'reviewed_evidence':True, 'message_kind':'nonproprietary_research_inquiry'}

class GateTest(unittest.TestCase):
    def test_read_only_green_is_not_delivery(self):
        r=gate.inspect(ready()); self.assertTrue(r['submission_authorized']);self.assertEqual(r['status'],'REVIEWED_ONLY');self.assertIn('NOT_SENT',r['delivery_claim'])
    def test_default_denial(self): self.assertFalse(gate.inspect({})['submission_authorized'])
    def test_no_signature(self):
        p=ready();p['human_approval']['explicit']=False;self.assertFalse(gate.inspect(p)['submission_authorized'])
    def test_recipients_are_exact(self):
        p=ready();p['recipient']='other@example.com';self.assertFalse(gate.inspect(p)['submission_authorized'])
    def test_body_edit_fails(self):
        p=ready();p['body']+=' Added content';self.assertFalse(gate.inspect(p)['submission_authorized'])
    def test_attachment_change_fails(self):
        p=ready();p['attachments']=[{'sha256':'0'*64}];self.assertFalse(gate.inspect(p)['submission_authorized'])
    def test_private_financial_data_fails(self):
        p=ready();p['material_flags']['private_financial_data']=True;self.assertFalse(gate.inspect(p)['submission_authorized'])
    def test_genomic_data_fails(self):
        p=ready();p['material_flags']['human_genomic_data']=True;self.assertFalse(gate.inspect(p)['submission_authorized'])
    def test_unverified_channel_fails(self):
        p=ready();p['verified_official_channel']=False;self.assertFalse(gate.inspect(p)['submission_authorized'])
    def test_ip_guard(self):
        p=ready();p['has_proprietary_ip']=True;self.assertFalse(gate.inspect(p)['submission_authorized'])
    def test_spacex_unsolicited_ideas_guard(self):
        p=ready();p['target']='SpaceX';self.assertFalse(gate.inspect(p)['submission_authorized'])
    def test_spending_limit_fails(self):
        p=ready();p['spending_usd']=1;self.assertFalse(gate.inspect(p)['submission_authorized'])
    def test_unverified_evidence_fails(self):
        p=ready();p['reviewed_evidence']=False;self.assertFalse(gate.inspect(p)['submission_authorized'])

if __name__=='__main__':unittest.main()
