import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import studio as s


class Checks(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.job=json.loads((ROOT/'examples/brief.json').read_text(encoding='utf-8'))
        for name in 'ABC':
            shutil.copyfile(ROOT/('examples/'+name+'.svg'),self.base/(name+'.svg'))

    def run_job(self):
        return s.check(self.job,self.base)

    def block(self,pattern):
        with self.assertRaisesRegex(ValueError,pattern):
            self.run_job()

    def material(self):
        self.job.update(stage='material',permissions_checked=True,approved_public_copy=True,
                        selected_proof_hash=self.run_job()['proof_hashes']['B'])

    def test_six_routes(self):
        self.assertEqual(len(s.ROUTES),6)
        all_keys=set()
        for page,keys in s.ROUTES.items():
            contents=s.route(page)
            self.assertIn('Studio Director',contents)
            for k in keys:
                all_keys.add(k)
                self.assertIn('name: '+k+'\n',contents)
        self.assertEqual(all_keys,{x.name for x in (ROOT/'skills').iterdir() if x.is_dir()})
        self.assertEqual(len(all_keys),13)

    def test_demo(self):
        self.assertEqual(self.run_job()['next'],'confirm_sources_and_permissions')
        self.assertFalse(self.run_job()['publish'])

    def test_two_only(self):
        self.job['candidates'].pop()
        self.block('至少三张')

    def test_duplicate_proof(self):
        self.job['candidates'][0]['proof']='B.svg'
        self.block('重复')

    def test_duplicate_idea(self):
        for k in ('mechanism','framing'):
            self.job['candidates'][0][k]=self.job['candidates'][2][k]
        self.block('两稿')

    def test_path_escape(self):
        self.job['candidates'][0]['proof']='../x.svg'
        self.block('越界')

    def test_wrong_shape(self):
        p=self.base/'C.svg'
        p.write_text(p.read_text().replace('0 0 540 960','0 0 540 958'))
        self.block('9:16')

    def test_missing_decision(self):
        self.job['candidates'][0]['decision']=''
        self.block('每稿')

    def test_concept_changed(self):
        self.material()
        p=self.base/'B.svg'
        p.write_text(p.read_text()+' ')
        self.block('变化')

    def test_permissions(self):
        self.material()
        self.job['permissions_checked']=False
        self.block('授权')

    def test_rank_unverified(self):
        self.material()
        self.job['rank_source']=''
        self.block('排名来源')

    def test_rank_omit(self):
        self.material()
        self.job['rank']='omit'
        self.block('残留')

    def test_no_image_needed(self):
        self.material()
        self.assertEqual(self.run_job()['next'],'compose_from_originals')

    def test_asset(self):
        self.material()
        self.job.update(asset_request='窗边纸张',asset_privacy_reviewed=True)
        result=self.run_job()
        self.assertEqual(result['next'],'make_one_layer')
        self.assertNotIn('UCL',result['image_brief'])

    def test_sensitive(self):
        self.material()
        self.job.update(asset_request='student@example.invalid',asset_privacy_reviewed=True)
        self.block('私人')

    def test_careers(self):
        self.material()
        self.job.update(page='value',jobs='fortune',job_sources=['reference'])
        self.block('集团关系')

    def test_contacts(self):
        self.material()
        self.job.update(page='topic',copy=['咨询电话'])
        self.block('内页')

    def test_review_without_file(self):
        self.material()
        self.job.update(stage='review')
        self.block('本地相对路径')

    def test_review_bound_to_real_file_bytes(self):
        # Only tests header and record handling with artificial bytes. No image claim.
        self.material()
        def chunk(k,d):
            return s.struct.pack('>I',len(d))+k+d+s.struct.pack('>I',s.zlib.crc32(k+d))
        hdr=s.struct.pack('>IIBBBBB',1080,1920,1,0,0,0,0)
        b=bytes.fromhex('89504e470d0a1a0a')+chunk(b'IHDR',hdr)+chunk(b'IDAT',s.zlib.compress(bytes(136*1920)))+chunk(b'IEND',b'')
        with self.assertRaisesRegex(ValueError,'PNG'):
            s.size(b[:-10]+b'xx'+b[-8:])
        (self.base/'case.png').write_bytes(b)
        self.job.update(stage='review',proof_png='case.png',reviewed_sha256='old')
        self.block('SHA-256')
        self.job['reviewed_sha256']=s.h(b)
        remaining=self.run_job()['missing']
        self.assertIn('code_left',remaining)
        self.job['checks']={k:{'result':'pass','evidence':'test-only'} for k in remaining}
        self.job['checks']['privacy']['result']='untested'
        self.assertEqual(self.run_job()['missing'],['privacy'])
        self.job['checks']['privacy']['result']='pass'
        self.assertEqual(self.run_job()['next'],'human_review')
        self.assertFalse(self.run_job()['publish'])


if __name__=='__main__':
    unittest.main()
