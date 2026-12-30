"""Reproducible Chromium regression suite. Run: python -m unittest discover -s tests -v"""
import functools, http.server, os, pathlib, shutil, threading, unittest, json
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]
P='career_studio_playbook_v2::'; L='eccles_playbook_v1::'
ASSESS='SCORE: Strong\nWHY: clear\nSTRENGTH: specific\nFIX: tighten\nCRUX: Hit - clear'
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
class BrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT)))
        threading.Thread(target=cls.server.serve_forever,daemon=True).start(); cls.url=f'http://127.0.0.1:{cls.server.server_port}/index.html'
        cls.pw=sync_playwright().start(); exe=os.getenv('CHROMIUM_PATH') or shutil.which('chromium')
        cls.browser=cls.pw.chromium.launch(headless=True,**({'executable_path':exe} if exe else {}))
    @classmethod
    def tearDownClass(cls): cls.browser.close();cls.pw.stop();cls.server.shutdown();cls.server.server_close()
    def setUp(self):
        self.ctx=self.browser.new_context(viewport={'width':1440,'height':1000},accept_downloads=True); self.page=self.ctx.new_page();self.errors=[]
        self.page.on('pageerror',lambda e:self.errors.append(str(e))); self.page.on('dialog',lambda d:d.accept());self.simulated=os.getenv('CAREER_STUDIO_SIMULATE_STORAGE')=='1'
        if self.simulated:self.load_simulated({})
        else:self.page.goto(self.url)
        self.sample=self.page.evaluate('SAMPLE'); self.key=self.page.evaluate('keyFor(SAMPLE)')
    def load_simulated(self,seed):
        html=(ROOT/'index.html').read_text(); shim="""<script>class TestStorage{constructor(seed){this.map=new Map(Object.entries(seed))}getItem(k){return this.map.has(k)?this.map.get(k):null}setItem(k,v){this.map.set(k,String(v))}removeItem(k){this.map.delete(k)}clear(){this.map.clear()}};Object.defineProperty(window,'Storage',{value:TestStorage,configurable:true});Object.defineProperty(window,'localStorage',{value:new TestStorage(SEED),configurable:true});</script>""".replace('SEED',json.dumps(seed));self.page.set_content(html.replace('<head>','<head>'+shim,1),wait_until='load')
    def reload(self):
        if not self.simulated:self.page.reload();return
        seed=self.ev('Object.fromEntries(localStorage.map)');self.page.close();self.page=self.ctx.new_page();self.page.on('pageerror',lambda e:self.errors.append(str(e)));self.page.on('dialog',lambda d:d.accept());self.load_simulated(seed)
    def tearDown(self):
        self.ctx.close();self.assertEqual(self.errors,[])
    def ev(self,js,arg=None): return self.page.evaluate(js,arg)
    def sample_load(self): self.page.locator('#tab1').click();self.page.locator('#sampleBtn').click();self.assertEqual(self.page.locator('#questions .card').count(),5)
    def rate(self,id='q_01',v=4): self.page.locator(f'.rate button[data-q="{id}"][data-v="{v}"]').click()
    def answer(self,text,id='q_01'):
        box=self.page.locator(f'.answer-input[data-q="{id}"]'); card=box.locator('xpath=ancestor::details');
        if not box.is_visible():card.locator('summary').click()
        box.fill(text)
    def save(self):self.page.locator('#saveJobBtn').click();self.assertIn('Saved in this browser',self.page.locator('#saveStatus').inner_text())
    def load(self,data):
        import json
        self.page.locator('#tab2').click();b=self.page.locator('#reopenLoadBtn');
        if b.is_visible():b.click()
        self.page.locator('#jsonIn').fill(json.dumps(data));self.page.locator('#loadBtn').click()
    def records(self):return self.ev('Object.keys(savedIndex()).map(k=>({key:k,rec:loadSaved(k)}))')
    def test_01_sample_save_reopen(self):
        self.sample_load();self.answer('My original story');self.rate();self.save();self.sample_load();self.assertEqual(self.ev('STATE.answers.q_01'),'My original story');self.assertEqual(self.ev('STATE.ratings.q_01'),4)
    def test_02_regeneration_preserves_original(self):
        self.sample_load();self.answer('Original story');self.rate();self.answer('Second story','q_02');self.rate('q_02',3);self.save();d=self.sample;d['questions'][0]['question']='Different question';self.load(d)
        self.assertFalse(self.ev('STATE.saved'));self.assertIsNone(self.ev('STATE.answers.q_01'));self.assertEqual(self.ev('STATE.answers.q_02'),'Second story');self.save();rows=self.records();self.assertEqual(len(rows),2);self.assertEqual(next(x for x in rows if x['key']==self.key)['rec']['answers']['q_01'],'Original story')
        self.page.locator('#tab3').click();self.page.locator(f'.open-saved[data-key="{self.key}"]').click();self.assertEqual(self.ev('STATE.answers.q_01'),'Original story')
    def test_03_legacy_import_conflict_and_roundtrip(self):
        rec={'data':self.sample,'answers':{'q_01':'Legacy answer'},'ratings':{'q_01':4},'savedAt':10};legacy=L+self.key[len(P):]
        self.ev('x=>doImport(JSON.stringify(x))',{'format':'eccles-playbook-backup','version':1,'jobs':{legacy:rec}});self.assertEqual(len(self.records()),1);self.assertEqual(self.records()[0]['rec']['answers']['q_01'],'Legacy answer')
        rec['answers']['q_01']='Conflict answer';self.ev('x=>doImport(JSON.stringify(x))',{'format':'eccles-playbook-backup','version':1,'jobs':{legacy:rec}});self.assertEqual(len(self.records()),2)
        bundle=self.ev('bundleAll()');self.ev('localStorage.clear()');self.ev('x=>doImport(JSON.stringify(x))',bundle);self.assertEqual(len(self.records()),2);self.assertEqual({x['rec']['answers']['q_01'] for x in self.records()},{'Legacy answer','Conflict answer'})
    def test_04_migration_once_and_delete(self):
        legacy=L+self.key[len(P):];self.ev('x=>{localStorage.removeItem(CONFIG.storagePrefix+"__migration_vd1");localStorage.setItem(LEGACY_PREFIX+"__index",JSON.stringify({[x.k]:"old"}));localStorage.setItem(x.k,JSON.stringify({data:SAMPLE,answers:{q_01:"old"},savedAt:10}));migrateLegacyStorage()}',{'k':legacy})
        self.assertEqual(len(self.records()),1);self.ev('k=>deleteSavedKey(k)',self.key);self.reload();self.assertEqual(len(self.records()),0);self.assertIsNotNone(self.ev('k=>localStorage.getItem(k)',legacy))
    def test_05_recovery_newer_than_saved(self):
        self.sample_load();self.answer('Saved');self.save();self.ev('()=>{const r=loadSaved(STATE.key);localStorage.setItem(draftKey(),JSON.stringify({...r,key:STATE.key,answers:{q_01:"Newer draft"},savedAt:r.savedAt+1000}));}');self.reload();self.assertTrue(self.page.locator('#recoveryBar').is_visible());self.page.locator('#recoveryResumeBtn').click();self.assertEqual(self.ev('STATE.answers.q_01'),'Newer draft');self.assertFalse(self.ev('STATE.saved'));self.save();self.assertEqual(len(self.records()),2);self.assertIsNone(self.ev('getDraft()'))
    def test_06_storage_failure_draft_and_retry(self):
        self.sample_load();self.answer('Saved');self.save();self.ev('()=>{window.origSet=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k===STATE.key)throw new DOMException("quota","QuotaExceededError");return origSet.call(this,k,v)}}');self.answer('New draft');self.assertIn('Save failed',self.page.locator('#saveStatus').inner_text());self.assertEqual(self.ev('getDraft().answers.q_01'),'New draft');self.assertEqual(self.ev('loadSaved(STATE.key).answers.q_01'),'Saved');self.ev('()=>{Storage.prototype.setItem=origSet}');self.save();self.assertEqual(self.ev('loadSaved(STATE.key).answers.q_01'),'New draft')
    def test_07_stale_coaching_persists(self):
        self.sample_load();self.answer('First answer');self.page.locator('.coach-paste[data-q="q_01"]').fill(ASSESS);self.page.locator('.apply-coach[data-q="q_01"]').click();self.assertEqual(self.ev('assessmentMetrics().quality'),100);self.save();self.answer('Edited answer');self.assertIsNone(self.ev('assessmentMetrics().quality'));self.assertEqual(self.ev('assessmentMetrics().coverage'),0);self.reload();self.page.locator('#tab3').click();self.page.locator('.open-saved').click();self.assertIn('outdated',self.page.locator('.score-source[data-q="q_01"]').inner_text());self.assertIsNone(self.ev('assessmentMetrics().quality'));self.page.locator('.coach-paste[data-q="q_01"]').fill(ASSESS);self.page.locator('.apply-coach[data-q="q_01"]').click();self.assertEqual(self.ev('assessmentMetrics().quality'),100)
    def test_08_malformed_input_and_visible_warnings(self):
        self.load({'questions':[None,42,{}]});self.assertTrue(self.page.locator('#errBox').is_visible());d=self.sample;d['competencies']={};d['questions'][0]['type']=123;d['meta']['inputCompleteness']=42;d['questions'].append(None);self.load(d);self.assertEqual(self.page.locator('#questions .card').count(),5);self.assertTrue(self.page.locator('#warnBox').is_visible());self.assertFalse(self.page.locator('#loadArea').is_visible());self.page.locator('#dismissWarnings').click();self.assertFalse(self.page.locator('#warnBox').is_visible())
    def test_09_score_policy_consistency(self):
        self.sample_load();self.rate('q_01',4);self.rate('q_02',0);self.assertEqual(self.page.locator('#dScore').inner_text(),'50%');self.assertEqual(self.ev('composite()'),50);self.assertEqual(self.ev('assessmentMetrics().coverage'),40);self.save();self.assertEqual(self.ev('readinessFor(loadSaved(STATE.key))'),50);self.assertEqual(self.ev('STATE.history.at(-1).r'),50)
    def test_10_accessible_tabs_and_modal(self):
        self.page.locator('#tourBtn').click();self.page.keyboard.press('Tab');self.assertEqual(self.ev('document.activeElement.id'),'tourSkip');self.page.keyboard.press('Shift+Tab');self.assertEqual(self.ev('document.activeElement.id'),'tourNext');self.page.keyboard.press('Escape');self.assertEqual(self.ev('document.activeElement.id'),'tourBtn');self.page.locator('#tab1').focus();self.page.keyboard.press('End');self.assertEqual(self.ev('document.activeElement.id'),'tab3');self.assertEqual(self.page.locator('#tab3').get_attribute('aria-selected'),'true');self.assertEqual(self.page.locator('#tab1').get_attribute('tabindex'),'-1');self.assertEqual(self.page.locator('label[for="f_stage"]').count(),1)
    def test_11_mobile_layout(self):
        self.page.set_viewport_size({'width':375,'height':812});self.assertTrue(self.ev('document.documentElement.scrollWidth<=innerWidth'));self.sample_load();self.assertTrue(self.ev('document.documentElement.scrollWidth<=innerWidth'));self.assertTrue(self.page.locator('#dash').is_visible())
    def test_12_dirty_switch_blocked_and_export(self):
        self.sample_load();self.answer('Unsaved');self.page.locator('#tab1').click();self.page.locator('#sampleBtn').click();self.assertEqual(self.ev('STATE.answers.q_01'),'Unsaved');self.assertTrue(self.ev('STATE.dirty'));self.assertEqual(len(self.ev('Object.keys(bundleAll().jobs)')),1);self.page.locator('#tab2').click();self.page.locator('#discardChangesBtn').click();self.assertFalse(self.ev('STATE.dirty'))
    def test_13_prompt_and_coach_validation(self):
        self.page.locator('#f_role').fill('Analyst');self.page.locator('#f_full').fill('Analyze data and communicate findings.');self.page.locator('#buildBtn').click();self.assertIn('OUTPUT SCHEMA',self.page.locator('#promptOut').input_value());self.assertFalse(self.ev('parseAssessment("SCORE: Not strong\\nWHY: x\\nSTRENGTH: x\\nFIX: x\\nCRUX: Hit - x").ok'));self.assertFalse(self.ev('parseAssessment("SCORE: Strong").ok'))
    def test_14_duplicate_ids_and_unsafe_keys(self):
        d=self.sample;d['questions'][1]['id']='q_01';d['questions'][2]['id']='q_local_2';d['questions'][3]['id']='__proto__';d['questions'][4]['id']='bad"id';self.load(d);ids=self.ev('STATE.data.questions.map(q=>q.id)');self.assertEqual(len(set(ids)),5);self.assertNotIn('__proto__',ids);self.rate(ids[3]);self.assertEqual(self.ev('assessmentMetrics().rated'),1)
    def test_15_brand_and_no_external_runtime(self):
        self.assertIn('Role-Specific Interview Playbook',self.page.title());self.assertEqual(self.page.locator('meta[name="version"]').get_attribute('content'),'vE.3');self.assertEqual(self.page.locator('link[rel="icon"]').get_attribute('href'),'favicon.svg');self.assertEqual(self.page.locator('script[src]').count(),0);self.assertEqual(self.page.locator('link[href*="fonts.googleapis"]').count(),0)
    def test_16_failed_index_write_keeps_original(self):
        self.sample_load();self.answer('Saved');self.save();self.ev('()=>{window.origSet=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k===CONFIG.storagePrefix+"__index")throw new DOMException("quota","QuotaExceededError");return origSet.call(this,k,v)}}');self.answer('New');self.assertIn('Save failed',self.page.locator('#saveStatus').inner_text());self.assertEqual(self.ev('loadSaved(STATE.key).answers.q_01'),'Saved');self.assertEqual(self.ev('getDraft().answers.q_01'),'New');self.ev('()=>{Storage.prototype.setItem=origSet}');self.save()
    def test_17_external_record_change_preserves_both(self):
        self.sample_load();self.answer('Original');self.save();self.ev('()=>{const r=loadSaved(STATE.key);r.answers.q_01="Other tab";r.savedAt+=100;localStorage.setItem(STATE.key,JSON.stringify(r))}');self.answer('This tab');self.assertEqual(len(self.records()),2);self.assertEqual({x['rec']['answers']['q_01'] for x in self.records()},{'Other tab','This tab'})
    def test_18_invalid_import_skipped(self):
        self.ev('x=>doImport(JSON.stringify(x))',{'format':'career-studio-playbook-backup','version':2,'jobs':{self.key:{'data':{'questions':[None]}}}});self.assertEqual(len(self.records()),0);self.assertIn('1 skipped',self.page.locator('#ioMsg').text_content())
    def test_19_backup_download_and_import(self):
        self.sample_load();self.answer('Saved');self.save();self.page.locator('#tab3').click();
        if self.simulated:self.page.locator('#exportBtn').click()
        else:
            with self.page.expect_download(timeout=10000) as dl:self.page.locator('#exportBtn').click()
            self.assertTrue(dl.value.suggested_filename.endswith('.json'))
        text=self.page.locator('#exportText').input_value();self.assertIn('Saved',text);self.ev('localStorage.clear()');self.page.locator('#importBtn').click();self.page.locator('#importText').fill(text);self.page.locator('#importTextBtn').click();self.assertEqual(len(self.records()),1)
    def build(self,mode='quick'):
        self.page.locator('#f_role').fill('Analyst');self.page.locator('#f_full').fill('Analyze data and communicate findings.')
        self.page.locator(f'input[name="prepMode"][value="{mode}"]').check();self.page.locator('#buildBtn').click()
        return self.page.locator('#promptOut').input_value()
    def test_20_first_visit_progressive_disclosure(self):
        self.assertFalse(self.page.locator('#tourOverlay').is_visible());self.assertTrue(self.page.locator('#f_role').is_visible());self.assertTrue(self.page.locator('#f_full').is_visible());self.assertFalse(self.page.locator('#f_company').is_visible());self.assertTrue(self.page.locator('#resumePracticeBtn').is_disabled());self.assertTrue(self.page.locator('input[value="quick"]').is_checked())
        self.page.locator('#advancedContext summary').click();self.assertTrue(self.page.locator('#f_company').is_visible());self.page.locator('#tourBtn').click();self.assertTrue(self.page.locator('#tourOverlay').is_visible());self.page.locator('#tourSkip').click()
    def test_21_mode_prompt_budgets(self):
        for mode,limits,core in [('quick','5–8',3),('focused','12–20',5),('comprehensive','25–50',8)]:
            prompt=self.build(mode);self.assertIn(f'Generate {limits} questions total INCLUDING',prompt);self.assertIn(f'core floor: at least {core} questions',prompt);self.assertIn('OUTPUT SCHEMA',prompt);self.assertIn('Every competency must have at least one question',prompt)
    def test_22_structured_input_and_clear(self):
        self.page.locator('#buildBtn').click();self.assertTrue(self.page.locator('#formErr').is_visible());self.assertEqual(self.ev('document.activeElement.id'),'f_role');self.page.locator('#f_role').fill('Analyst');self.page.locator('#advancedContext summary').click();self.page.locator('#f_company').fill('Acme');self.page.locator('#f_resp').fill('Build dashboards');self.page.locator('input[value="focused"]').check();self.page.locator('#buildBtn').click();prompt=self.page.locator('#promptOut').input_value();self.assertIn('RESPONSIBILITIES:\nBuild dashboards',prompt);self.assertIn('COMPANY: Acme',prompt);self.page.locator('#clearFormBtn').click();self.page.locator('#clearFormBtn').click();self.assertEqual(self.page.locator('#f_role').input_value(),'');self.assertFalse(self.page.locator('#f_company').is_visible());self.assertTrue(self.page.locator('input[value="quick"]').is_checked());self.assertFalse(self.page.locator('#builtWrap').is_visible())
    def test_23_mode_saved_and_out_of_range_warning(self):
        self.build('focused');self.page.locator('#toStep2Btn').click();self.assertEqual(self.ev('document.activeElement.id'),'jsonIn');self.load(self.sample);self.assertIn('Focused Prep requested',self.page.locator('#warnBox').inner_text());self.assertEqual(self.ev('STATE.inputs.mode'),'focused');self.save();self.reload();self.page.locator('#resumePracticeBtn').click();self.assertEqual(self.ev('STATE.inputs.mode'),'focused');self.page.locator('#tab1').click();self.assertTrue(self.page.locator('input[value="focused"]').is_checked());self.assertEqual(self.page.locator('#f_role').input_value(),'Analyst')
    def test_24_resume_active_and_saved(self):
        self.sample_load();self.answer('In progress');self.page.locator('#tab1').click();self.page.locator('#resumePracticeBtn').click();self.assertEqual(self.ev('STATE.answers.q_01'),'In progress');self.assertTrue(self.ev('STATE.dirty'));self.save();self.reload();self.assertFalse(self.page.locator('#resumePracticeBtn').is_disabled());self.page.locator('#resumePracticeBtn').click();self.assertEqual(self.ev('STATE.answers.q_01'),'In progress')
    def test_25_resume_recovery_draft(self):
        self.sample_load();self.answer('Recover me');self.reload();self.assertIn('Recover unsaved practice',self.page.locator('#resumeHint').inner_text());self.page.locator('#resumePracticeBtn').click();self.assertEqual(self.ev('STATE.answers.q_01'),'Recover me');self.assertTrue(self.ev('STATE.dirty'))
    def test_26_mobile_first_fields_visible(self):
        self.page.set_viewport_size({'width':375,'height':812});self.assertTrue(self.ev('document.documentElement.scrollWidth<=innerWidth'));self.assertLess(self.page.locator('#f_role').bounding_box()['y'],812);self.assertLess(self.page.locator('#f_full').bounding_box()['y']+self.page.locator('#f_full').bounding_box()['height'],812);self.assertFalse(self.page.locator('#f_company').is_visible())
    def test_27_existing_backup_mode_compatibility(self):
        rec={'data':self.sample,'inputs':{'role':'Legacy role','full':'Posting'},'answers':{'q_01':'Legacy answer'},'savedAt':10};self.ev('x=>doImport(JSON.stringify(x))',{'format':'career-studio-playbook-backup','version':2,'jobs':{self.key:rec}});self.page.locator('#resumePracticeBtn').click();self.assertEqual(self.ev('STATE.answers.q_01'),'Legacy answer');self.assertEqual(self.ev('STATE.inputs.mode'),'');self.page.locator('#tab1').click();self.assertTrue(self.page.locator('input[value="quick"]').is_checked());self.assertEqual(self.page.locator('#f_full').input_value(),'Posting')
    def test_28_invalid_coaching_ui_no_exception(self):
        self.sample_load();self.answer('An answer');self.page.locator('.coach-paste[data-q="q_01"]').fill('SCORE: Not strong');self.page.locator('.apply-coach[data-q="q_01"]').click();self.assertIsNone(self.ev('STATE.ratings.q_01'));self.assertTrue(self.page.locator('.coach-err[data-q="q_01"]').is_visible())
    def batch_setup(self):
        self.sample_load();self.answer('Evidence A');self.answer('Evidence B','q_02');self.page.locator('#batchPanel summary').click();self.page.locator('#batchChoices input[value="q_01"]').check();self.page.locator('#batchChoices input[value="q_02"]').check();self.page.locator('#buildBatch').click();return self.ev('batchRequest.token')
    def batch_response(self,token,ids=('q_01','q_02')):
        return {'requestId':token,'assessments':[{'id':i,'score':'Strong','why':'Clear evidence','strength':'Specific','fix':'Tighten','crux':'Hit - clear'} for i in ids]}
    def submit_batch(self,d):
        self.page.locator('#batchReply').fill(json.dumps(d));self.page.locator('#applyBatch').click()
    def test_29_focus_navigation_preserves_answers(self):
        self.sample_load();self.page.locator('#focusView').click();self.assertEqual(self.page.locator('#questions .card:visible').count(),1);self.assertTrue(self.page.locator('#answer-q_01').is_visible());self.answer('First answer');self.page.locator('#nextBottom').click();self.assertTrue(self.page.locator('#answer-q_02').is_visible());self.page.locator('#prevBottom').click();self.assertEqual(self.page.locator('#answer-q_01').input_value(),'First answer');self.page.locator('#fullView').click();self.assertEqual(self.page.locator('#questions .card:visible').count(),5)
    def test_30_filters_and_refresh(self):
        self.sample_load();self.page.locator('#filterStage').select_option('panel');self.assertEqual(self.page.locator('#questions .card:visible').count(),2);self.page.locator('#filterStatus').select_option('solid');self.assertEqual(self.page.locator('#questions .card:visible').count(),0);self.page.locator('#clearFilters').click();self.rate();self.page.locator('#filterStatus').select_option('solid');self.assertEqual(self.page.locator('#questions .card:visible').count(),1);self.rate();self.assertEqual(self.page.locator('#questions .card:visible').count(),1);self.page.locator('#refreshFilters').click();self.assertEqual(self.page.locator('#questions .card:visible').count(),0)
    def test_31_recommendation_uses_current_scores(self):
        self.sample_load();first=self.ev('recommendation()[0].id');self.rate(first);self.assertNotEqual(self.ev('recommendation()[0].id'),first);self.page.locator('#startRecommended').click();self.assertEqual(self.page.locator('#questions .card:visible').count(),1);self.assertEqual(self.ev('practiceView.mode'),'focus');self.assertLessEqual(self.ev('practiceView.ids.length'),3)
    def test_32_batch_success_persistence(self):
        token=self.batch_setup();self.assertIn('Evidence A',self.page.locator('#batchPrompt').input_value());self.submit_batch(self.batch_response(token));self.assertEqual(self.ev('assessmentMetrics().rated'),2);self.assertEqual(self.ev('STATE.sources.q_02'),'coach');self.assertTrue(self.page.locator('#applyBatch').is_disabled());self.save();self.reload();self.page.locator('#resumePracticeBtn').click();self.assertEqual(self.ev('assessmentMetrics().rated'),2);self.assertIn('Clear evidence',self.ev('STATE.coachNotes.q_01'))
    def test_33_batch_rejects_invalid_atomically(self):
        token=self.batch_setup();cases=[self.batch_response('wrong'),self.batch_response(token,('q_01',)),self.batch_response(token,('q_01','q_01')),self.batch_response(token,('q_01','unknown'))];bad=self.batch_response(token);bad['assessments'][1]['score']='Not strong';cases.append(bad);bad=self.batch_response(token);bad['assessments'][1]['fix']='';cases.append(bad)
        for d in cases:self.submit_batch(d);self.assertEqual(self.ev('assessmentMetrics().rated'),0);self.assertIn('No assessments applied',self.page.locator('#batchStatus').inner_text())
    def test_34_batch_rejects_changed_answer_or_rating(self):
        token=self.batch_setup();self.answer('Changed answer');self.submit_batch(self.batch_response(token));self.assertEqual(self.ev('assessmentMetrics().rated'),0);self.assertIn('changed',self.page.locator('#batchStatus').inner_text());self.page.locator('#buildBatch').click();token=self.ev('batchRequest.token');self.rate('q_01',2);self.submit_batch(self.batch_response(token));self.assertEqual(self.ev('STATE.ratings.q_01'),2);self.assertIsNone(self.ev('STATE.ratings.q_02'))
    def test_35_interviewer_questions_optional_and_saved(self):
        self.sample_load();self.assertIn('General preparation',self.page.locator('#askSource').inner_text());self.assertGreater(self.page.locator('#askQuestions li').count(),0);d=self.sample;d['interviewerQuestions']=[{'question':'What does success look like?','audience':'Manager','why':'Clarify goals'},None,{'question':42}];self.load(d);self.assertEqual(self.page.locator('#askQuestions li').count(),1);self.assertIn('AI-generated',self.page.locator('#askSource').inner_text());self.save();self.reload();self.page.locator('#resumePracticeBtn').click();self.assertIn('What does success look like?',self.page.locator('#askQuestions').inner_text())
    def test_36_summary_privacy_and_freshness(self):
        self.sample_load();self.answer('PRIVATE EVIDENCE');self.answer('OTHER PRIVATE','q_02');self.page.locator('.coach-paste[data-q="q_01"]').fill(ASSESS);self.page.locator('.apply-coach[data-q="q_01"]').click();self.page.locator('#summaryOptions summary').click();self.page.locator('#advisorSummary').click();text=self.page.locator('#summaryText').inner_text();self.assertNotIn('PRIVATE EVIDENCE',text);self.assertNotIn('OTHER PRIVATE',text);self.assertNotIn('WHY: clear',text);self.assertIn('1 AI',text);self.page.locator('#summaryChoices input[value="q_01"]').check();self.page.locator('#includeNotes').check();self.page.locator('#advisorSummary').click();text=self.page.locator('#summaryText').inner_text();self.assertIn('PRIVATE EVIDENCE',text);self.assertIn('WHY: clear',text);self.assertNotIn('OTHER PRIVATE',text);self.answer('Changed');self.assertFalse(self.page.locator('#summaryPreview').is_visible());self.page.locator('#daySummary').click();self.assertIn('Outdated coaching',self.page.locator('#summaryText').inner_text())
    def test_37_summary_print_isolated_and_mobile(self):
        self.sample_load();self.page.set_viewport_size({'width':375,'height':812});self.page.locator('#focusView').click();self.assertTrue(self.ev('document.documentElement.scrollWidth<=innerWidth'));self.page.locator('#summaryOptions summary').click();self.page.locator('#daySummary').click();self.assertTrue(self.ev('document.documentElement.scrollWidth<=innerWidth'));self.page.emulate_media(media='print');self.ev('document.body.classList.add("summary-print")');self.assertTrue(self.page.locator('#summaryText').is_visible());self.assertFalse(self.page.locator('#questions').is_visible());self.assertFalse(self.page.locator('#dash').is_visible());self.ev('document.body.classList.remove("summary-print")');self.page.emulate_media(media='screen')
    def test_38_batch_reset_on_switch(self):
        self.batch_setup();self.save();self.sample_load();self.assertIsNone(self.ev('batchRequest'));self.assertEqual(self.page.locator('#batchPrompt').input_value(),'');self.assertTrue(self.page.locator('#applyBatch').is_disabled());self.assertFalse(self.page.locator('#summaryPreview').is_visible())
    def test_39_interviewer_prompt_schema(self):
        prompt=self.build();self.assertIn('"interviewerQuestions"',prompt);self.assertIn('questions the candidate can ask interviewers',prompt)
    def test_40_batch_selection_limits_and_prompt_privacy(self):
        d=self.sample;d['questions'].append(dict(d['questions'][0],id='q_06',question='Sixth question'));self.load(d);self.page.locator('#batchPanel summary').click();self.page.locator('#buildBatch').click();self.assertIn('one to five',self.page.locator('#batchStatus').inner_text());self.assertTrue(self.page.locator('#applyBatch').is_disabled());
        for i in range(1,7):self.answer('PRIVATE '+str(i),f'q_{i:02}');self.page.locator(f'#batchChoices input[value="q_{i:02}"]').check()
        self.page.locator('#buildBatch').click();self.assertTrue(self.page.locator('#applyBatch').is_disabled());self.page.locator('#batchChoices input[value="q_06"]').uncheck();self.page.locator('#buildBatch').click();self.assertNotIn('PRIVATE 6',self.page.locator('#batchPrompt').input_value());self.assertIn('PRIVATE 5',self.page.locator('#batchPrompt').input_value())
    def test_41_competency_filter_reserved_id(self):
        d=self.sample;old=d['competencies'][0]['id'];d['competencies'][0]['id']='all';
        for q in d['questions']:
            if q['competencyId']==old:q['competencyId']='all'
        self.load(d);self.page.locator('#filterComp').select_option('comp:all');self.assertEqual(self.page.locator('#questions .card:visible').count(),1);self.page.locator('#clearFilters').click();self.assertEqual(self.page.locator('#questions .card:visible').count(),5)
    def test_42_batch_storage_failure_preserves_draft(self):
        token=self.batch_setup();self.save();self.ev('()=>{window.origSet=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k===STATE.key)throw new DOMException("quota","QuotaExceededError");return origSet.call(this,k,v)}}');self.submit_batch(self.batch_response(token));self.assertIn('Save failed',self.page.locator('#batchStatus').inner_text());self.assertEqual(self.ev('getDraft().ratings.q_01'),4);self.assertEqual(self.ev('getDraft().ratings.q_02'),4);self.assertIsNone(self.ev('loadSaved(STATE.key).ratings.q_01'));self.ev('()=>{Storage.prototype.setItem=origSet}');self.save();self.assertEqual(self.ev('loadSaved(STATE.key).ratings.q_02'),4)
    def test_43_stale_generation_guard(self):
        self.page.locator('#f_role').fill('Analyst');self.page.locator('#f_full').fill('Analyze data and communicate findings.');self.page.locator('#buildBtn').click()
        self.assertFalse(self.page.locator('#copyPromptBtn').is_disabled());self.page.locator('#f_role').fill('Engineer');self.assertTrue(self.page.locator('#copyPromptBtn').is_disabled());self.assertTrue(self.page.locator('#toStep2Btn').is_disabled())
        self.page.locator('#tab2').click();self.page.locator('#jsonIn').fill(json.dumps(self.sample));self.page.locator('#loadBtn').click();self.assertIn('changed',self.page.locator('#errBox').inner_text());self.assertIsNone(self.ev('STATE.data'))
        self.page.locator('#tab1').click();self.page.locator('#buildBtn').click();self.assertFalse(self.page.locator('#copyPromptBtn').is_disabled());self.page.locator('input[name="prepMode"][value="focused"]').check();self.assertTrue(self.page.locator('#copyPromptBtn').is_disabled())
    def test_44_individual_assessment_integrity(self):
        self.sample_load();self.answer('Evidence');box=self.page.locator('.coach-paste[data-q="q_01"]');apply=self.page.locator('.apply-coach[data-q="q_01"]')
        for bad in [ASSESS+'\nSCORE: Weak',ASSESS.replace('FIX: tighten','FIX: '),ASSESS.replace('CRUX: Hit - clear','CRUX: Hit'),ASSESS+'\nWHY: repeated']:
            box.fill(bad);apply.click();self.assertIsNone(self.ev('STATE.ratings.q_01'));self.assertTrue(self.page.locator('.coach-err[data-q="q_01"]').is_visible())
        box.fill(ASSESS);apply.click();self.assertEqual(self.ev('STATE.ratings.q_01'),4)
        self.page.locator('.copy-coach[data-q="q_01"]').click();self.answer('Changed evidence');box.fill(ASSESS);apply.click();self.assertIsNone(self.ev('assessmentMetrics().quality'));self.assertIn('changed',self.page.locator('.coach-err[data-q="q_01"]').inner_text());self.page.locator('.copy-coach[data-q="q_01"]').click();box.fill(ASSESS);apply.click();self.assertEqual(self.ev('assessmentMetrics().quality'),100)
    def test_45_self_rating_evidence_and_invalidation(self):
        self.sample_load();self.rate();self.assertIn('no transcript',self.page.locator('.score-source[data-q="q_01"]').inner_text());self.answer('New evidence');self.assertIsNone(self.ev('STATE.ratings.q_01'));self.rate();self.assertIn('transcript provided',self.page.locator('.score-source[data-q="q_01"]').inner_text());self.answer('Edited evidence');self.assertIsNone(self.ev('STATE.ratings.q_01'));self.assertEqual(self.ev('assessmentMetrics().rated'),0)
    def test_46_retry_and_guidance(self):
        self.sample_load();self.answer('Evidence');self.page.locator('.coach-paste[data-q="q_01"]').fill(ASSESS);self.page.locator('.apply-coach[data-q="q_01"]').click();self.assertEqual(self.page.locator('.refine-tip[data-q="q_01"]').inner_text(),'tighten');self.page.locator('.refine-retry[data-q="q_01"]').click();self.assertEqual(self.page.locator('.answer-input[data-q="q_01"]').input_value(),'Evidence');self.assertTrue(self.ev('document.activeElement.classList.contains("answer-input")'));self.answer('Revised evidence');self.assertIsNone(self.ev('assessmentMetrics().quality'));self.assertIn('changed',self.page.locator('.refine-tip[data-q="q_01"]').inner_text())
    def test_47_duration_and_blank_ai(self):
        self.sample_load();self.page.locator('.refine-retry[data-q="q_01"]').click();self.page.locator('.coach-paste[data-q="q_01"]').fill(ASSESS);self.page.locator('.apply-coach[data-q="q_01"]').click();self.assertIsNone(self.ev('STATE.ratings.q_01'));self.answer('word '*140);self.assertIn('1m 00s',self.page.locator('.refine-duration[data-q="q_01"]').inner_text());self.answer('word '*140,'q_04');self.assertIn('vary in length',self.page.locator('.refine-duration[data-q="q_04"]').inner_text())
    def test_48_handoff_and_mobile(self):
        self.page.set_viewport_size({'width':375,'height':812});self.page.locator('#f_role').fill('Analyst');self.page.locator('#f_full').fill('Analyze data.');self.page.locator('#buildBtn').click();self.assertEqual(self.page.locator('#builtWrap .refine-ai-links a').count(),3);self.assertTrue(self.ev('document.documentElement.scrollWidth<=innerWidth'));self.page.locator('#toStep2Btn').click();self.assertEqual(self.page.locator('label[for="jsonIn"]').inner_text(),'Paste your AI-generated interview plan');self.assertTrue(self.ev('document.activeElement.id==="jsonIn"'))
if __name__=='__main__': unittest.main(verbosity=2)
