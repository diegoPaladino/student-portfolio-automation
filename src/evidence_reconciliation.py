"""Private, conservative external evidence reconciliation and bounded derivatives.

Source classification is provenance, never formal approval. Original media are
read only; only optimized pixels enter the existing school photo store.
"""
import argparse
import collections
import difflib
import hashlib
import io
import json
import os
import re
import shutil
import sqlite3
import unicodedata
import uuid
import warnings
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageOps
from src import core, settings
from src.portfolio_composition import atomic_json, output_root

EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp'}
DEFAULT_RESERVE = 2 * 1024**3


def normalize_name(value):
    return ''.join(c for c in unicodedata.normalize('NFKD', value).casefold()
                   if c.isalnum() and not unicodedata.combining(c))


def identity(folder_name, students):
    name = normalize_name(folder_name)
    exact = [s['id'] for s in students if normalize_name(s['name']) == name]
    candidates = sorted(((difflib.SequenceMatcher(None, name, normalize_name(s['name'])).ratio(), s['id'])
                         for s in students), reverse=True)
    return dict(student_id=exact[0] if len(exact) == 1 else None,
                identity_status='exact' if len(exact) == 1 else 'review_identity',
                suggestions=[dict(student_id=sid, similarity=round(score, 4)) for score, sid in candidates[:3]])


def requirement_for(filename, catalog):
    match = re.fullmatch(r'(CAPA|P(\d{1,2}))_F(\d{1,2})', Path(filename).stem, re.IGNORECASE)
    if not match:
        return None
    project = 0 if match[1].upper() == 'CAPA' else int(match[2])
    rid = f'{project:02d}-{int(match[3])}'
    return rid if rid in catalog else None


def file_hash(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def private_plan_path(run):
    if not re.fullmatch('[0-9a-f]{32}', run):
        raise ValueError('Identificador de lote inválido.')
    return output_root() / 'reconciliation' / (run + '.json')


def _safe_source(plan, relative):
    root = Path(plan['source']).resolve(strict=True)
    candidate = root / relative
    if Path(relative).is_absolute() or '..' in Path(relative).parts or not candidate.resolve().is_relative_to(root):
        raise ValueError('Origem externa inválida.')
    # Reject junctions/symlinks at every level, including Windows reparse points.
    for part in [root, *candidate.parents, candidate]:
        if part == root or root in part.parents:
            if part.is_symlink() or getattr(part.lstat(), 'st_file_attributes', 0) & 0x400:
                raise ValueError('Atalho externo não permitido.')
    path = candidate.resolve(strict=True)
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError('Origem externa inválida.')
    return path


def _walk(folder):
    def fail(error):
        raise error
    for base, dirs, files in os.walk(folder, followlinks=False, onerror=fail):
        dirs[:] = sorted(d for d in dirs if not (Path(base)/d).is_symlink()
                         and not getattr((Path(base)/d).lstat(), 'st_file_attributes', 0) & 0x400)
        for name in sorted(files):
            path = Path(base)/name
            if path.suffix.lower() in EXTENSIONS:
                yield path


def scan(source, excluded=(), progress=None, resume=None):
    root = Path(source).resolve(strict=True)
    if not root.is_dir():
        raise ValueError('Selecione uma pasta de origem.')
    # A source inside managed storage would recursively ingest previous exports.
    if (root.is_relative_to(settings.DATA.resolve()) or settings.DATA.resolve().is_relative_to(root)
            or root.is_relative_to(output_root()) or output_root().is_relative_to(root)):
        raise ValueError('A origem não pode ser o armazenamento privado gerenciado.')
    students = core.rows('SELECT id,name FROM students ORDER BY id')
    catalog = {r['id'] for r in core.rows('SELECT id FROM requirements')}
    excluded_names = {normalize_name(s) for s in excluded} | {
        'systemvolumeinformation', 'found000', 'pjrogramaclassificador', 'programaclassificador'}
    plan = (json.loads(private_plan_path(resume).read_text(encoding='utf-8')) if resume else
            dict(schema=1, run=uuid.uuid4().hex, source=str(root), created_at=datetime.now(timezone.utc).isoformat(),
                 folders=[], items=[], excluded=[], settings=dict(max_side=1800, quality=85, reserve_bytes=DEFAULT_RESERVE)))
    if Path(plan['source']).resolve() != root or any(i.get('photo_id') for i in plan['items']):
        raise ValueError('Retome somente um inventário da mesma origem, antes da importação.')
    previous = {i['relative']: i for i in plan['items']}
    previous_folders = {f['folder']:f for f in plan['folders']}
    plan.update(folders=[],items=[],excluded=[],phase='scanning')
    plan.setdefault('scan_attempts',[]).append(dict(started_at=datetime.now(timezone.utc).isoformat()))
    atomic_json(private_plan_path(plan['run']),plan)
    try:
        for folder in sorted(root.iterdir()):
            if not folder.is_dir():
                continue
            if (normalize_name(folder.name) in excluded_names or folder.is_symlink()
                    or getattr(folder.lstat(), 'st_file_attributes', 0) & 0x400):
                plan['excluded'].append(folder.name)
                continue
            match = identity(folder.name, students)
            old_folder=previous_folders.get(folder.name)
            if old_folder and old_folder['identity_status']=='operator_confirmed':
                match=old_folder
            entry = dict(folder=folder.name, **{k:v for k,v in match.items() if k!='folder'})
            plan['folders'].append(entry)
            for path in _walk(folder):
                relative = path.relative_to(root).as_posix()
                metadata=path.stat()
                item = dict(key=hashlib.sha256(relative.encode()).hexdigest(), relative=relative,
                            folder=folder.name, student_id=match['student_id'],
                            requirement_id=requirement_for(path.name, catalog), bytes=metadata.st_size,mtime_ns=metadata.st_mtime_ns)
                item['status'] = ('review_identity' if not match['student_id'] else
                                  'unclassified' if not item['requirement_id'] else 'candidate')
                plan['items'].append(item)
                if item['requirement_id']:
                    old=previous.get(relative,{})
                    try:
                        if old.get('source_sha256') and (old.get('bytes'),old.get('mtime_ns'))==(item['bytes'],item['mtime_ns']):
                            item['source_sha256']=old['source_sha256']
                        else:
                            item['source_sha256'] = file_hash(_safe_source(plan, relative))
                    except (OSError, ValueError) as error:
                        item['status'] = 'read_error'
                        if isinstance(error,OSError) and getattr(error,'winerror',None) in (21,1006,1167):
                            raise
                if len(plan['items'])%5==0:
                    atomic_json(private_plan_path(plan['run']),plan)
                if progress:
                    progress(len(plan['items']))
            atomic_json(private_plan_path(plan['run']),plan)
    except OSError as error:
        plan['phase']='interrupted'
        plan['scan_attempts'][-1].update(error_type=type(error).__name__,winerror=getattr(error,'winerror',None))
        atomic_json(private_plan_path(plan['run']),plan)
        return plan
    plan['phase']='scanned'
    _conflicts(plan)
    atomic_json(private_plan_path(plan['run']), plan)
    return plan


def _conflicts(plan):
    fields = collections.defaultdict(list)
    photographs = collections.defaultdict(list)
    for item in plan['items']:
        if item['status'] == 'candidate':
            fields[item['student_id'], item['requirement_id']].append(item)
            photographs[item['student_id'], item.get('source_sha256')].append(item)
    for group in [*fields.values(), *photographs.values()]:
        if len(group) > 1:
            for item in group:
                item['status'] = 'review_conflict'


def confirm_identity(plan, folder_name, student_id):
    """Explicit operator correction; fuzzy suggestions never authorize ingestion."""
    if not core.rows('SELECT id FROM students WHERE id=?', (student_id,)):
        raise ValueError('Aluno inexistente.')
    folder = next(f for f in plan['folders'] if f['folder'] == folder_name)
    if any(f['folder'] != folder_name and f['student_id'] == student_id for f in plan['folders']):
        raise ValueError('Aluno já associado a outra pasta; revise individualmente.')
    if any(i.get('photo_id') for i in plan['items'] if i['folder'] == folder_name):
        raise ValueError('Pasta já importada; preserve o histórico e revise individualmente.')
    folder.update(student_id=student_id, identity_status='operator_confirmed')
    for item in plan['items']:
        if item['folder'] == folder_name:
            item['student_id'] = student_id
            item['status'] = ('candidate' if item.get('source_sha256') else 'read_error') if item['requirement_id'] else 'unclassified'
    _conflicts(plan)
    atomic_json(private_plan_path(plan['run']), plan)


def optimize(path, max_side=1800, quality=85, expected_hash=None):
    if not 160 <= max_side <= 4096 or not 60 <= quality <= 95:
        raise ValueError('Parâmetros de otimização inválidos.')
    # Hash and decode through the same open handle, never retain original bytes.
    with Path(path).open('rb') as stream:
        digest = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
        if expected_hash and digest.hexdigest() != expected_hash:
            raise ValueError('A origem mudou desde a reconciliação.')
        stream.seek(0)
        with warnings.catch_warnings():
            warnings.simplefilter('error', Image.DecompressionBombWarning)
            with Image.open(stream) as original:
                if original.format not in ('JPEG', 'PNG', 'WEBP') or original.width * original.height > 60_000_000:
                    raise ValueError('Imagem inválida ou grande demais.')
                with ImageOps.exif_transpose(original) as oriented:
                    oriented.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
                    with oriented.convert('RGB') as rgb:
                        # New pixel-only image strips EXIF/GPS/comments/ICC and source names.
                        with Image.new('RGB', rgb.size, 'white') as clean:
                            clean.paste(rgb)
                            result = io.BytesIO()
                            clean.save(result, format='JPEG', quality=quality, optimize=True, subsampling=0)
                            content = result.getvalue()
                            size = clean.size
    return content, dict(source_sha256=digest.hexdigest(), derivative_sha256=hashlib.sha256(content).hexdigest(),
                         width=size[0], height=size[1], bytes=len(content))


def ensure_space(needed, reserve_bytes=DEFAULT_RESERVE):
    if reserve_bytes < 0 or needed < 0:
        raise ValueError('Reserva inválida.')
    if shutil.disk_usage(settings.DATA).free - needed < reserve_bytes:
        raise OSError('Reserva operacional de armazenamento insuficiente.')


def pilot(plan, count=12, max_side=1800, quality=85, reserve_bytes=DEFAULT_RESERVE):
    if plan.get('phase')!='scanned':
        raise ValueError('Conclua ou retome o inventário antes do piloto.')
    candidates = [i for i in plan['items'] if i['status'] == 'candidate']
    # Spread the sample across sorted candidates, covering multiple children/modules.
    selected = [candidates[min(len(candidates)-1, j*len(candidates)//min(count,len(candidates)))]
                for j in range(min(count, len(candidates)))] if count > 0 else []
    if not selected:
        raise ValueError('Sem candidatos inequívocos para o piloto.')
    samples = []
    folder = output_root()/'reconciliation'/'pilots'/plan['run']
    for item in selected:
        ensure_space(32*1024**2, reserve_bytes)
        try:
            data, stats = optimize(_safe_source(plan, item['relative']), max_side, quality, item['source_sha256'])
            folder.mkdir(parents=True, exist_ok=True)
            (folder/(item['key']+'.jpg')).write_bytes(data)
            samples.append(dict(key=item['key'], source_bytes=item['bytes'], **stats))
        except (OSError, ValueError, SyntaxError, Image.DecompressionBombError, Image.DecompressionBombWarning) as error:
            samples.append(dict(key=item['key'], error_type=type(error).__name__))
    good = [s for s in samples if 'bytes' in s]
    if not good:
        raise ValueError('Nenhuma amostra válida; processamento bloqueado.')
    # Conservatively use the larger of observed max and 150% of sample average.
    per_file = max(max(s['bytes'] for s in good), sum(s['bytes'] for s in good)/len(good)*1.5)
    estimate = int(per_file*len(candidates))
    ensure_space(estimate+64*1024**2, reserve_bytes)
    plan['settings'] = dict(max_side=max_side, quality=quality, reserve_bytes=reserve_bytes)
    if plan.get('pilot'):
        plan.setdefault('pilot_history',[]).append(plan['pilot'])
    plan['pilot'] = dict(samples=samples, estimated_bytes=estimate, candidate_count=len(candidates),
                         source_bytes=sum(i['bytes'] for i in candidates), visual_accepted=False,
                         measured_at=datetime.now(timezone.utc).isoformat())
    atomic_json(private_plan_path(plan['run']), plan)
    return plan['pilot']


def _initialize_provenance():
    with core.connection() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS evidence_sources(
            source_sha256 TEXT NOT NULL, student_id INTEGER NOT NULL REFERENCES students(id),
            requirement_id TEXT NOT NULL REFERENCES requirements(id), photo_id INTEGER NOT NULL REFERENCES photos(id),
            derivative_sha256 TEXT NOT NULL, source_key TEXT NOT NULL, max_side INTEGER NOT NULL, quality INTEGER NOT NULL,
            created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY(source_sha256,student_id,requirement_id))''')


def _register(item, content, stats, config):
    """Business associations, provenance and audit share a single DB transaction."""
    digest = stats['derivative_sha256']
    target = settings.IMAGES/(digest+'.jpg')
    settings.IMAGES.mkdir(parents=True, exist_ok=True)
    with core.connection() as db:
        provenance = db.execute('SELECT photo_id,derivative_sha256 FROM evidence_sources WHERE source_sha256=? AND student_id=? AND requirement_id=?',
                                (item['source_sha256'], item['student_id'], item['requirement_id'])).fetchone()
        existing = db.execute('SELECT id,photo_id,state FROM evidence WHERE student_id=? AND requirement_id=?',
                              (item['student_id'], item['requirement_id'])).fetchone()
        if existing:
            if provenance and existing['photo_id'] == provenance['photo_id']:
                prior = db.execute('SELECT path,width,height,digest FROM photos WHERE id=?',(existing['photo_id'],)).fetchone()
                stored = core.photo_path(prior['path'])
                if file_hash(stored) != provenance['derivative_sha256']:
                    raise ValueError('Falha de integridade do derivado existente.')
                prior_stats = dict(source_sha256=item['source_sha256'],derivative_sha256=prior['digest'],
                                   width=prior['width'],height=prior['height'],bytes=stored.stat().st_size)
                return dict(status='imported', photo_id=existing['photo_id'], evidence_id=existing['id'], state=existing['state'], reused=True,derivative=prior_stats)
            return dict(status='review_existing', state=existing['state'])
        if provenance:
            # An operator removed a previous association; never silently recreate it.
            return dict(status='review_removed')
        photo = db.execute('SELECT id FROM photos WHERE digest=?', (digest,)).fetchone()
        if photo:
            pid = photo['id']
        else:
            if target.exists():
                if file_hash(target) != digest:
                    raise ValueError('Falha de integridade do derivado.')
            else:
                temporary = target.with_name(target.name+'.'+uuid.uuid4().hex+'.tmp')
                try:
                    with temporary.open('xb') as stream:
                        stream.write(content);stream.flush();os.fsync(stream.fileno())
                    os.replace(temporary,target)
                finally:
                    temporary.unlink(missing_ok=True)
            pid = db.execute('INSERT INTO photos(digest,path,original_name,width,height) VALUES (?,?,?,?,?)',
                             (digest,target.relative_to(settings.DATA).as_posix(),'evidence-optimized.jpg',stats['width'],stats['height'])).lastrowid
            core.audit(db, 'import_photo', pid)
        if db.execute('SELECT 1 FROM evidence WHERE student_id=? AND photo_id=?',(item['student_id'],pid)).fetchone():
            return dict(status='review_duplicate')
        eid = db.execute("INSERT INTO evidence(photo_id,student_id,requirement_id,state) VALUES (?,?,?,'Recebida')",
                         (pid,item['student_id'],item['requirement_id'])).lastrowid
        core.audit(db, 'associate', eid)
        db.execute('INSERT INTO evidence_sources(source_sha256,student_id,requirement_id,photo_id,derivative_sha256,source_key,max_side,quality) VALUES (?,?,?,?,?,?,?,?)',
                   (item['source_sha256'],item['student_id'],item['requirement_id'],pid,digest,item['key'],config['max_side'],config['quality']))
        return dict(status='imported', photo_id=pid, evidence_id=eid, state='Recebida', reused=False)


def import_plan(plan, progress=None, limit=None):
    if not plan.get('pilot'):
        raise ValueError('Execute o piloto antes de importar.')
    config = plan['settings']
    ensure_space(plan['pilot']['estimated_bytes']+64*1024**2, config['reserve_bytes'])
    _initialize_provenance()
    candidates = [i for i in plan['items'] if i['status'] in ('candidate','failed')]
    if limit is not None:
        candidates = candidates[:limit]
    for index, item in enumerate(candidates):
        try:
            ensure_space(32*1024**2, config['reserve_bytes'])
            content, stats = optimize(_safe_source(plan,item['relative']), config['max_side'],config['quality'],item['source_sha256'])
            ensure_space(len(content)+2*1024**2, config['reserve_bytes'])
            outcome = _register(item,content,stats,config)
            item.update(derivative=stats)
            item.update(outcome)
            del content
        except (OSError, ValueError, SyntaxError, sqlite3.Error, Image.DecompressionBombError, Image.DecompressionBombWarning) as error:
            item.update(status='failed',error_type=type(error).__name__)
            atomic_json(private_plan_path(plan['run']), plan)
            # Storage guard aborts safely; no later item consumes the reserve.
            if isinstance(error, OSError) and shutil.disk_usage(settings.DATA).free < config['reserve_bytes']+32*1024**2:
                raise
        atomic_json(private_plan_path(plan['run']), plan)
        if progress:
            progress(index+1,len(candidates))
    return summary(plan)


def approve_batch(plan, item_keys, confirmed=False):
    if not confirmed:
        raise ValueError('Aprovação formal exige confirmação explícita da revisão consolidada.')
    selected = [i for i in plan['items'] if i['key'] in set(item_keys)]
    changed = 0
    with core.connection() as db:
        for item in selected:
            if item['status'] != 'imported':
                continue
            row = db.execute('''SELECT e.id,e.state,p.path FROM evidence e JOIN photos p ON p.id=e.photo_id
                JOIN evidence_sources s ON s.photo_id=e.photo_id AND s.student_id=e.student_id AND s.requirement_id=e.requirement_id
                WHERE e.id=? AND e.student_id=? AND e.requirement_id=? AND e.photo_id=? AND s.source_sha256=? AND s.derivative_sha256=?''',
                (item['evidence_id'],item['student_id'],item['requirement_id'],item['photo_id'],item['source_sha256'],item['derivative']['derivative_sha256'])).fetchone()
            if row and row['state'] == 'Recebida' and file_hash(core.photo_path(row['path'])) == item['derivative']['derivative_sha256']:
                db.execute("UPDATE evidence SET state='Aprovada' WHERE id=?",(row['id'],))
                core.audit(db,'state:Aprovada',row['id'])
                changed += 1
    # Never reset existing rejected/in-review/approved decisions.
    plan.setdefault('approval_events',[]).append(dict(time=datetime.now(timezone.utc).isoformat(),changed=changed,selected=len(selected)))
    atomic_json(private_plan_path(plan['run']), plan)
    return changed


def summary(plan):
    items = plan['items']
    optimized = [i for i in items if i.get('derivative') and i['status']=='imported']
    original = sum(i['bytes'] for i in optimized)
    derivative = sum(i['derivative']['bytes'] for i in optimized)
    unique = {i['derivative']['derivative_sha256']:i['derivative']['bytes'] for i in optimized}
    return dict(run=plan['run'], phase=plan.get('phase'), folders=len(plan['folders']),
                unambiguous_folders=sum(f['student_id'] is not None for f in plan['folders']),
                ambiguous_folders=sum(f['student_id'] is None for f in plan['folders']),
                photographs=len(items), recognized=sum(i['requirement_id'] is not None for i in items),
                unclassified=sum(i['requirement_id'] is None for i in items),
                statuses=dict(collections.Counter(i['status'] for i in items)), optimized=len(optimized),
                source_bytes=original, derivative_bytes=derivative,
                unique_derivatives=len(unique),unique_derivative_bytes=sum(unique.values()),
                reduction=1-derivative/original if original else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=['scan','pilot','import','summary'])
    parser.add_argument('--source')
    parser.add_argument('--run')
    parser.add_argument('--resume')
    parser.add_argument('--sample',type=int,default=12)
    args = parser.parse_args()
    if args.command == 'scan':
        plan = scan(args.source,resume=args.resume,progress=lambda done:print(f'{done} arquivos examinados',flush=True) if done%50==0 else None)
    else:
        plan = json.loads(private_plan_path(args.run).read_text(encoding='utf-8'))
        if args.command == 'pilot': pilot(plan,args.sample)
        if args.command == 'import': import_plan(plan)
    print(json.dumps(summary(plan),ensure_ascii=True))
    return 1 if (plan.get('phase')=='interrupted' or
                 args.command=='import' and any(i['status']=='failed' for i in plan['items'])) else 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError,ValueError,sqlite3.Error):
        print('Operação não concluída. Preserve a origem e consulte o lote privado para retomada.')
        raise SystemExit(1)
