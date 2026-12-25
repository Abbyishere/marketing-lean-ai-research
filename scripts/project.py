#!/usr/bin/env python3
"""Offline configuration validation and local template builds."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OWN = ROOT / 'deliverables/own-research'
TARGETS = {'journal': ROOT/'journal/journal.tex', **{n: OWN/n/(n+'.tex') for n in ('paper1','thesis','elsevier')}}

def config():
    text = (ROOT/'README.md').read_text()
    block = re.search(r'```yaml\s*\n(.*?)\n```', text, re.S)
    if not block:
        raise ValueError('README configuration block is missing')
    values = {}
    current = None
    for line in block[1].splitlines():
        if not line.strip():
            continue
        pair = re.fullmatch(r'([A-Z_]+):(?: (.*))?', line)
        if pair:
            current, value = pair.groups()
            if current in values:
                raise ValueError('Duplicate configuration key: '+current)
            values[current] = json.loads(value) if value else []
        elif re.fullmatch(r'  - .*', line) and current and isinstance(values[current], list):
            values[current].append(json.loads(line[4:]))
        else:
            raise ValueError('Use the documented quoted scalar/list configuration syntax')
    schema = json.loads((ROOT/'config-schema.json').read_text())
    if list(values) != list(schema):
        raise ValueError('Configuration key order must match config-schema.json')
    for key, kind in schema.items():
        value = values[key]
        valid = isinstance(value, str) if kind == 'scalar' else isinstance(value, list) and all(isinstance(x,str) for x in value)
        if not valid:
            raise ValueError('Incorrect configuration type: '+key)
    for key, size in {'PRIMARY_RESEARCH_QUESTIONS':5,'TARGET_JOURNALS':6,'THAI_REVIEW_COPY':3}.items():
        if len(values[key]) != size:
            raise ValueError('Wrong list size: '+key)
    return values

def escape(text):
    table = {'\\':r'\textbackslash{}', '{':r'\{', '}':r'\}', '&':r'\&', '%':r'\%', '$':r'\$', '#':r'\#', '_':r'\_', '~':r'\textasciitilde{}', '^':r'\textasciicircum{}'}
    return ''.join(table.get(c,c) for c in text)

def metadata(values):
    def field(key, fallback):
        return escape(values.get(key,'') or '['+fallback+']')
    common = {'ManuscriptTitle':field('RESEARCH_TOPIC','Research title'), 'ManuscriptAuthors':field('AUTHORS','Author'), 'TheoryName':field('THEORY_NAME','Framework'), 'TargetJournalsList':escape(', '.join(x for x in values['TARGET_JOURNALS'] if x) or '[Target venues]')}
    own = {'ProjectTitle':common['ManuscriptTitle'],'ProjectAuthors':common['ManuscriptAuthors'],'StudentName':common['ManuscriptAuthors'],'AdvisorName':field('ADVISOR','Advisor'),'InstitutionName':field('INSTITUTION','Institution')}
    for path, data in [(ROOT/'journal/project-config.tex', common),(OWN/'metadata.tex',own)]:
        has_refs = bool(re.search(r'@\w+\s*[{(]', (ROOT/'journal/library.bib').read_text()))
        content = '% REVIEW COMMENT: Generated from README.md; edit the configuration there.\n' + '\\newif\\ifHasReferences\n\\HasReferences' + ('true' if has_refs else 'false') + '\n' +''.join('\\newcommand{\\'+k+'}{'+v+'}\n' for k,v in data.items())
        if not path.exists() or path.read_text()!=content:
            path.write_text(content)

def check(names):
    required = ['latexmk','pdflatex','kpsewhich']
    if any(l.strip() and not l.lstrip().startswith('%') for l in (ROOT/'journal/library.bib').read_text().splitlines()):
        required.append('bibtex')
    missing = [n for n in required if not shutil.which(n)]
    packages = ['fontenc.sty','inputenc.sty','geometry.sty','natbib.sty','hyperref.sty']
    if set(names)&{'paper1','paper2'}:
        packages += ['IEEEtran.cls','IEEEtran.bst']
    if 'elsevier' in names:
        packages += ['elsarticle.cls','elsarticle-harv.bst']
    if shutil.which('kpsewhich'):
        for package in packages:
            if subprocess.run(['kpsewhich',package],capture_output=True).returncode:
                missing.append(package)
    for name in names:
        if not TARGETS[name].is_file():
            missing.append(str(TARGETS[name].relative_to(ROOT)))
    if missing:
        raise RuntimeError('Missing local dependencies/inputs: '+', '.join(missing))

def build(name):
    tex = TARGETS[name]
    jobs = [(tex.stem,tex.name)] if name=='journal' else [(name+'-clean',tex.name)]
    for job, source in jobs:
        command = ['latexmk','-norc','-pdf','-pdflatex=pdflatex -no-shell-escape %O %S','-interaction=nonstopmode','-halt-on-error','-jobname='+job,source]
        log = ROOT/'.log'/(job+'-build.log')
        log.parent.mkdir(exist_ok=True)
        with log.open('w') as stream:
            subprocess.run(command,cwd=tex.parent,stdout=stream,stderr=subprocess.STDOUT,check=True)
        pdf = tex.parent/(job+'.pdf')
        if not pdf.is_file() or not pdf.read_bytes().startswith(b'%PDF-'):
            raise RuntimeError('No valid PDF header for '+job)
        texlog = (tex.parent/(job+'.log')).read_text(errors='replace')
        warnings = [line for line in texlog.splitlines() if any(t in line for t in ['undefined','Overfull','Warning:'])]
        print(job+': PDF generated; '+str(len(warnings))+' warning lines')
        for warning in warnings:
            print('  '+warning)
    if name!='journal':
        shutil.copyfile(tex.parent/(name+'-clean.pdf'),tex.parent/(name+'.pdf'))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target',choices=list(TARGETS),default='journal')
    parser.add_argument('--all',action='store_true')
    parser.add_argument('--dry-run',action='store_true')
    parser.add_argument('--sync-only',action='store_true')
    args = parser.parse_args()
    values = config()
    names = list(TARGETS) if args.all else [args.target]
    if not args.sync_only:
        check(names)
    if args.dry_run:
        print('PASS: configuration and local dependencies; targets: '+', '.join(names)+'. No writes or network calls.')
        return
    metadata(values)
    if not args.sync_only:
        for name in names:
            build(name)

if __name__=='__main__':
    main()
